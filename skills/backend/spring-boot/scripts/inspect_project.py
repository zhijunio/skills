"""Locate build and contract evidence without executing project code."""

import argparse
import json
import os
from pathlib import Path
import re

from project_graph import GRADLE, gradle_evidence, impact, strip_noise

BUILDS = {"pom.xml", "build.gradle", "build.gradle.kts", "settings.gradle", "settings.gradle.kts",
          "libs.versions.toml"}
WRAPPERS = {"gradlew", "gradlew.bat", "mvnw", "mvnw.cmd"}
SKIP = {"build", "target", "out", "node_modules", "dist", "vendor"}
DEPENDENCIES = {
    "Spring Boot": r"org\.springframework\.boot|spring-boot-starter",
    "JPA": r"spring-boot-starter-data-jpa",
    "MyBatis-Plus": r"mybatis-plus",
    "JDBC": r"spring-boot-starter-jdbc",
    "Spring Data JDBC": r"spring-boot-starter-data-jdbc",
    "Flyway": r"flyway",
    "Liquibase": r"liquibase",
    "Lombok": r"lombok",
    "WebFlux": r"spring-boot-starter-webflux",
    "MVC": r"spring-boot-starter-web(?:mvc)?\b",
}
CONTRACTS = {
    "controllers": (r"@(?:(?:org\.springframework\.stereotype\.)?Controller"
                    r"|(?:org\.springframework\.web\.bind\.annotation\.)?RestController)(?![\w.])"),
    "advice": r"@(?:org\.springframework\.web\.bind\.annotation\.)?(?:Rest)?ControllerAdvice(?![\w.])",
    "response wrapping": r"\bResponseBodyAdvice\b",
    "security": r"\bSecurity(?:Web)?FilterChain\b",
    "HTTP tests": r"\b(?:MockMvc|WebTestClient|RestTestClient|HttpClient\.new(?:HttpClient|Builder))\b",
}


def inspect(root, changed=None):
    if not root.is_dir():
        raise ValueError("Expected a project directory")
    result = {"wrappers": [], "builds": {}, "locations": {}}
    files_by_path = {}
    for directory, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in SKIP)
        for name in sorted(files):
            path = Path(directory) / name
            if path.is_symlink() or not path.is_file():
                continue
            relative = path.relative_to(root).as_posix()
            if name in WRAPPERS:
                result["wrappers"].append(relative)
            elif name in BUILDS:
                text = path.read_text(encoding="utf-8", errors="replace")
                if name == "pom.xml":
                    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
                elif name == "libs.versions.toml":
                    text = re.sub(r"(?m)#.*$", "", text)
                else:
                    text = strip_noise(text)
                files_by_path[Path(relative)] = text
            elif path.suffix in {".java", ".kt"} and "src" in path.relative_to(root).parts:
                text = strip_noise(path.read_text(encoding="utf-8", errors="replace"), source=True)
                if path.suffix == ".kt":
                    text = re.sub(r"\b(?:this|super|return|break|continue)@\w+", " ", text)
                for label, pattern in CONTRACTS.items():
                    if label == "HTTP tests" and not re.search(r"(^|/)src/[^/]*test[^/]*/", relative, re.I):
                        continue
                    if re.search(pattern, text):
                        result["locations"].setdefault(label, []).append(relative)
    for path, text in files_by_path.items():
        if path.name in GRADLE:
            text += "\n" + gradle_evidence(files_by_path, path)
        result["builds"][path.as_posix()] = [label for label, pattern in DEPENDENCIES.items()
                                             if re.search(pattern, text)]
    if changed is not None:
        result["impact"] = impact(files_by_path, changed)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--impact", help="project-relative module or changed file for static dependency hints")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.root, args.impact), indent=2, ensure_ascii=False))
    except (OSError, ValueError) as error:
        parser.error(str(error))
