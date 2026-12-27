#!/usr/bin/env python3
"""Generate a Spring Boot project from Spring Initializr."""

import argparse
import base64
import hashlib
from http.client import IncompleteRead
import io
import json
from pathlib import Path, PurePosixPath
import re
import ssl
import stat
import sys
import tempfile
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.dom import minidom
from xml.parsers.expat import ExpatError
from zipfile import BadZipFile, ZipFile

INITIALIZR = "https://start.spring.io"
ASSETS = Path(__file__).resolve().parent.parent / "assets"
PROJECT_TYPE = "maven-project"
WRAPPER = "mvnw"
PACKAGE_NAME_PLACEHOLDER = "{packageName}"
PACKAGE_NAME = re.compile(r"[a-zA-Z_][a-zA-Z0-9_]*(?:\.[a-zA-Z_][a-zA-Z0-9_]*)*")


def download(path, *, accept=None):
    headers = {"Accept": accept} if accept else {}
    request = Request(INITIALIZR + path, headers=headers)
    for attempt in range(2):
        try:
            with urlopen(request, timeout=30) as response:
                return response.read()
        except (OSError, IncompleteRead) as error:
            cause = error.reason if isinstance(error, URLError) else error
            if attempt or not isinstance(cause, (IncompleteRead, ssl.SSLEOFError, ConnectionResetError, TimeoutError)):
                raise


def default_boot_version():
    metadata = json.loads(download("", accept="application/vnd.initializr.v2.3+json"))
    versions = [
        item["id"] for item in metadata["bootVersion"]["values"]
        if re.fullmatch(r"4\.\d+\.\d+", item["id"])
    ]
    if not versions:
        raise ValueError("Initializr offers no stable Spring Boot 4 version. Specify --boot-version.")
    return max(versions, key=lambda version: tuple(map(int, version.split("."))))


def extract_project(data, destination):
    with ZipFile(io.BytesIO(data)) as archive:
        for entry in archive.infolist():
            path = PurePosixPath(entry.filename)
            is_symlink = stat.S_ISLNK(entry.external_attr >> 16)
            if path.is_absolute() or ".." in path.parts or "\\" in entry.filename or is_symlink:
                raise ValueError(f"Unexpected ZIP entry: {entry.filename}")
        archive.extractall(destination)


def package_component(artifact_id):
    component = re.sub(r"[^A-Za-z0-9_]", "", artifact_id).lower()
    if not component or not component[0].isalpha():
        component = "app" + component
    return component


def check_coordinates(project, parameters):
    def element(node, name):
        values = [child for child in node.childNodes if child.localName == name]
        if len(values) != 1:
            raise ValueError(f"Expected one {name} in {node.localName} of pom.xml")
        return values[0]

    parent = element(project, "parent")
    for node, expected in ((parent, {"groupId": "org.springframework.boot",
                                    "artifactId": "spring-boot-starter-parent", "version": parameters["bootVersion"]}),
                           (project, {"groupId": parameters["groupId"], "artifactId": parameters["artifactId"]}),
                           (element(project, "properties"), {"java.version": parameters["javaVersion"]})):
        for name, value in expected.items():
            child = element(node, name)
            actual = "".join(n.data for n in child.childNodes if n.nodeType == n.TEXT_NODE).strip()
            if actual != value:
                raise ValueError(f"Initializr pom.xml does not match the requested {node.localName} {name}")


def install_architecture_test(staging, parameters):
    package_name = parameters["packageName"]
    template_path = ASSETS / "ArchUnitTests.java"
    template = template_path.read_text(encoding="utf-8")
    if template.count(PACKAGE_NAME_PLACEHOLDER) != 1:
        raise ValueError(f"Architecture test template must contain exactly one {PACKAGE_NAME_PLACEHOLDER} token")

    package_path = Path(*package_name.split("."))
    test_directory = staging / "src" / "test" / "java" / package_path
    test_directory.mkdir(parents=True, exist_ok=True)
    (test_directory / "ArchUnitTests.java").write_text(
        template.replace(PACKAGE_NAME_PLACEHOLDER, package_name), encoding="utf-8"
    )

    pom_path = staging / "pom.xml"
    try:
        pom = minidom.parseString(pom_path.read_bytes())
    except ExpatError as error:
        raise ValueError("Invalid Initializr pom.xml") from error
    check_coordinates(pom.documentElement, parameters)
    dependencies = next((node for node in pom.documentElement.childNodes
                         if node.localName == "dependencies"), None)
    if dependencies is None:
        raise ValueError("Could not add Taikai because pom.xml has no project dependencies")
    if not any(node.firstChild and node.firstChild.nodeValue.strip() == "taikai"
               for node in dependencies.getElementsByTagName("artifactId")):
        dependency = pom.createElement("dependency")
        for name, value in (("groupId", "com.enofex"), ("artifactId", "taikai"),
                            ("version", "3.0.0"), ("scope", "test")):
            element = pom.createElement(name)
            element.appendChild(pom.createTextNode(value))
            dependency.appendChild(pom.createTextNode("\n\t\t\t"))
            dependency.appendChild(element)
        dependency.appendChild(pom.createTextNode("\n\t\t"))
        dependencies.appendChild(pom.createTextNode("\t"))
        dependencies.appendChild(dependency)
        dependencies.appendChild(pom.createTextNode("\n\t"))
        pom_path.write_bytes(pom.toxml(encoding="UTF-8") + b"\n")

    services = staging / "src" / "test" / "resources" / "META-INF" / "services"
    services.mkdir(parents=True, exist_ok=True)
    (services / "com.enofex.taikai.checks.spi.TaikaiCheck").write_text(
        "com.enofex.taikai.checks.RequiredFilesCheck\n", encoding="utf-8"
    )
    (services / "com.enofex.taikai.exports.spi.TaikaiExport").write_text(
        "com.enofex.taikai.exports.MetricsMarkdownExport\n", encoding="utf-8"
    )


def merge_defaults(settings, defaults):
    for key, value in defaults.items():
        if key not in settings:
            settings[key] = value
        elif isinstance(value, dict) and isinstance(settings[key], dict):
            merge_defaults(settings[key], value)


def properties(settings, prefix=""):
    for key, value in settings.items():
        name = prefix + key
        if isinstance(value, dict):
            yield from properties(value, name + ".")
        else:
            if isinstance(value, list):
                value = ",".join(value)
            elif isinstance(value, bool):
                value = str(value).lower()
            yield f"{name}={value}"


def configure_project(staging, args):
    try:
        import yaml
    except ImportError as error:
        raise ValueError("Install PyYAML in the Python environment used for scaffold.py") from error

    dependencies = set(args.dependencies.split(","))
    mvc = bool(dependencies & {"web", "webmvc"})
    resources = staging / "src/main/resources"
    defaults = yaml.safe_load((ASSETS / "application.yaml").read_text(encoding="utf-8"))
    spring = defaults["spring"]
    spring["application"]["name"] = args.artifact_id
    if not mvc:
        spring.pop("main")
        spring.pop("data")
    if args.example == "user":
        spring["jpa"]["hibernate"] = {"ddl-auto": "validate"}
        spring["jackson"] = {
            "deserialization": {"accept-float-as-int": False},
            "mapper": {"allow-coercion-of-scalars": False},
        }
        defaults["server"] = {"address": "127.0.0.1"}
        defaults["springdoc"]["default-produces-media-type"] = "application/json"
        defaults["springdoc"]["swagger-ui"]["enabled"] = False
    if "docker-compose" not in dependencies:
        spring.pop("docker")
    if "data-jpa" not in dependencies:
        spring.pop("jpa")
    if "springdoc-openapi" in dependencies:
        defaults["springdoc"]["packages-to-scan"] = [args.package_name]
    else:
        defaults.pop("springdoc")
    if "actuator" not in dependencies:
        defaults.pop("management")

    if args.config_format == "yaml":
        path = resources / "application.yaml"
        if not path.exists() and path.with_suffix(".yml").exists():
            path = path.with_suffix(".yml")
        try:
            settings = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as error:
            raise ValueError("Cannot safely merge the Initializr YAML configuration") from error
        if settings is None:
            settings = {}
        if not isinstance(settings, dict):
            raise ValueError("Expected a YAML mapping in the Initializr configuration")
        merge_defaults(settings, defaults)
        path.write_text(yaml.safe_dump(settings, sort_keys=False), encoding="utf-8")
    else:
        path = resources / "application.properties"
        original = path.read_text(encoding="utf-8")
        keys = set(re.findall(r"(?m)^\s*([^\s=:#!]+)[\s=:]", original))
        additions = [line for line in properties(defaults) if line.split("=", 1)[0] not in keys]
        path.write_text("\n".join(additions) + "\n" + original, encoding="utf-8")

    if mvc:
        config = staging / "src/main/java" / Path(*args.package_name.split(".")) / "config"
        config.mkdir(exist_ok=True)
        template = (ASSETS / "GlobalExceptionHandler.java").read_text(encoding="utf-8")
        with (config / "GlobalExceptionHandler.java").open("x", encoding="utf-8") as handler:
            handler.write(template.replace(PACKAGE_NAME_PLACEHOLDER, args.package_name))

    files = {
        "README.md": f"# {args.artifact_id}\n\nUse Java {args.java_version}. Run `./mvnw verify` to build and test.\n",
        "AGENTS.md": "Keep business types in feature packages. Preserve public API contracts.\n"
                     "Run `./mvnw verify` after behavior changes and report skipped tests.\n",
        "renovate.json": '{"extends": ["config:recommended"]}\n',
    }
    for name, content in files.items():
        if not (staging / name).exists():
            (staging / name).write_text(content, encoding="utf-8")


def install_user_example(staging, package_name):
    example = ASSETS / "user-example"
    for source in sorted(example.glob("*/*/*.java")):
        scope, module, filename = source.relative_to(example).parts
        target = staging / "src" / scope / "java" / Path(*package_name.split(".")) / module
        target.mkdir(parents=True, exist_ok=True)
        with (target / filename).open("x", encoding="utf-8") as output:
            output.write(source.read_text(encoding="utf-8").replace(PACKAGE_NAME_PLACEHOLDER, package_name))
    migration = staging / "src/main/resources/db/migration/V1__create_users.sql"
    migration.parent.mkdir(parents=True, exist_ok=True)
    with migration.open("x", encoding="utf-8") as output:
        output.write((example / migration.name).read_text(encoding="utf-8"))


def starter(parameters, cache_dir, offline):
    query = urlencode(parameters)
    if cache_dir is None:
        return download("/starter.zip?" + query), None
    key = hashlib.sha256(query.encode()).hexdigest()
    path = cache_dir / (key + ".json")
    if not offline:
        return download("/starter.zip?" + query), path
    if not path.is_file():
        raise ValueError("No cached starter for these parameters. Prime the cache online with the same options.")
    entry = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(entry, dict) or entry.get("query") != query or not isinstance(entry.get("zip"), str):
        raise ValueError("Invalid cached starter metadata")
    data = base64.b64decode(entry["zip"], validate=True)
    if hashlib.sha256(data).hexdigest() != entry.get("sha256"):
        raise ValueError("Cached starter checksum mismatch")
    return data, None


def cache_starter(path, parameters, data):
    entry = {"query": urlencode(parameters), "sha256": hashlib.sha256(data).hexdigest(),
             "zip": base64.b64encode(data).decode("ascii")}
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as directory:
        pending = Path(directory) / path.name
        pending.write_text(json.dumps(entry), encoding="utf-8")
        pending.replace(path)


def generate(args):
    if args.output.exists() or args.output.is_symlink():
        raise FileExistsError(f"Target already exists: {args.output}")

    parameters = {
        "type": PROJECT_TYPE,
        "language": "java",
        "packaging": "jar",
        "configurationFileFormat": args.config_format,
        "name": args.artifact_id,
        "groupId": args.group_id,
        "artifactId": args.artifact_id,
        "packageName": args.package_name,
        "javaVersion": args.java_version,
        "bootVersion": args.boot_version or default_boot_version(),
        "dependencies": args.dependencies,
    }

    data, cache_path = starter(parameters, args.cache_dir, args.offline)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".spring-boot-", dir=args.output.parent) as temporary:
        staging = Path(temporary) / "project"
        staging.mkdir()
        extract_project(data, staging)

        wrapper_path = staging / WRAPPER
        wrapper_path.chmod(wrapper_path.stat().st_mode | stat.S_IXUSR)

        package_path = Path(*args.package_name.split("."))
        package_dir = staging / "src" / "main" / "java" / package_path
        if not any(package_dir.glob("*.java")):
            raise ValueError(f"Initializr did not generate the requested Java package: {args.package_name}")

        configure_project(staging, args)
        install_architecture_test(staging, parameters)
        if args.example == "user":
            install_user_example(staging, args.package_name)

        if cache_path:
            cache_starter(cache_path, parameters, data)
        if args.output.exists() or args.output.is_symlink():
            raise FileExistsError(f"Target already exists: {args.output}")
        staging.rename(args.output)

    print(f"Generated Spring Boot {parameters['bootVersion']} project at {args.output}")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Example:\n"
            "  python3 scripts/scaffold.py ../platform --artifact-id platform --group-id com.example\n"
            "\nRun from the skill directory. The output directory must not already exist."
        ),
    )
    parser.add_argument("output", type=Path, help="directory where Initializr generates the project")
    parser.add_argument(
        "--group-id", default="com.example", help="project group ID (default: com.example)"
    )
    parser.add_argument("--artifact-id", required=True, help="project artifact ID and name")
    parser.add_argument(
        "--package-name",
        help="Java base package; defaults to group ID plus a normalized artifact ID",
    )
    parser.add_argument(
        "--boot-version",
        help="Spring Boot version; omitted means the latest stable 4.x version offered by Initializr",
    )
    parser.add_argument("--java-version", default="21", help="Java version (default: 21)")
    parser.add_argument("--cache-dir", type=Path, help="save the validated starter in a trusted local directory")
    parser.add_argument("--offline", action="store_true", help="read only from --cache-dir, without network access")
    parser.add_argument(
        "--config-format",
        choices=("yaml", "properties"),
        default="yaml",
        help="Spring configuration file format (default: yaml)",
    )
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--example", choices=["user"], help="include the local MVC/JPA user example and its dependencies")
    selection.add_argument(
        "--dependencies",
        default="web,actuator,springdoc-openapi",
        help=(
            "comma-separated Initializr dependency IDs "
            "(default: web,actuator,springdoc-openapi; Initializr adds test dependencies)"
        ),
    )
    args = parser.parse_args()
    if args.offline and not (args.cache_dir and args.boot_version):
        parser.error("--offline requires --cache-dir and --boot-version")
    if args.cache_dir and args.output.resolve() in (args.cache_dir.resolve(), *args.cache_dir.resolve().parents):
        parser.error("Keep the starter cache outside the generated project")
    if args.example == "user":
        if not re.fullmatch(r"[1-9][0-9]*", args.java_version) or int(args.java_version) < 21:
            parser.error("--example user requires Java 21 or newer")
        args.dependencies = "web,validation,data-jpa,flyway,h2,security,actuator,springdoc-openapi"
    args.dependencies = ",".join(dep.strip() for dep in args.dependencies.split(",") if dep.strip())
    if not re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.-]*", args.artifact_id):
        parser.error("--artifact-id must be a simple Maven artifact ID")
    if args.package_name is None:
        args.package_name = f"{args.group_id}.{package_component(args.artifact_id)}"
    if not PACKAGE_NAME.fullmatch(args.package_name):
        parser.error("--package-name must be a dot-separated Java package")

    try:
        generate(args)
    except HTTPError as error:
        detail = error.read(2048).decode("utf-8", errors="replace")
        print(f"Initializr request failed ({error.code}): {detail}", file=sys.stderr)
        return 1
    except (OSError, IncompleteRead, ValueError, KeyError, BadZipFile) as error:
        print(f"Could not generate project: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
