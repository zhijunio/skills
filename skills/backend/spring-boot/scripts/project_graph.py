"""Collect literal build evidence without evaluating build files."""

from collections import defaultdict
from pathlib import Path
import re
from xml.etree import ElementTree

GRADLE = {"build.gradle", "build.gradle.kts"}
SETTINGS = {"settings.gradle", "settings.gradle.kts"}
PROJECT_DEPENDENCY = (
    r"""\b(?:\w*(?:implementation|api|runtimeOnly|compileOnly|annotationProcessor)\b\s*\(?"""
    r"""|add\s*\(\s*["'][\w.-]+["']\s*,)\s*"""
    r"""(?:(?:testFixtures|platform|enforcedPlatform)\s*\(\s*)?"""
    r"""project\s*\(\s*(?:path\s*[:=]\s*)?["']:([\w.:-]+)["']"""
)
TOKENS = re.compile(r'''"""[\s\S]*?"""|''' + r"'''[\s\S]*?'''" +
                    r'''|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|//[^\n]*|/\*[\s\S]*?\*/''')
GRADLE_ITEMS = re.compile(TOKENS.pattern + "|" + PROJECT_DEPENDENCY, re.I)


def strip_noise(text, source=False):
    def clean(match):
        token = match.group()
        if source or token.startswith("/"):
            return " " + "\n" * token.count("\n")
        return token

    text = TOKENS.sub(clean, text)
    if source:
        text = re.sub(r"(?m)^[ \t]*import\s+[\w.*]+(?:\s+as\s+\w+)?[ \t]*;?", "", text)
    return text


def catalog(text):
    libraries = {}
    section = None
    for line in text.splitlines():
        line = line.partition("#")[0].strip()
        if line.startswith("["):
            section = line
        elif section == "[libraries]" and "=" in line:
            key, value = line.split("=", 1)
            libraries[re.sub(r"[-_.]+", ".", key.strip(" \"'"))] = value
    return libraries


def gradle_root(directory, files):
    for base in (directory, *directory.parents):
        if any(base / name in files for name in SETTINGS):
            return base
    return Path(".")


def gradle_evidence(files, path):
    base = gradle_root(path.parent, files)
    libraries = catalog(files.get(base / "gradle/libs.versions.toml", ""))
    aliases = re.findall(r"\blibs\.([\w.]+)", strip_noise(files[path], source=True))
    return "\n".join(libraries.get(alias, "") for alias in aliases)


def maven_edges(files, edges):
    coordinates = defaultdict(list)
    references = defaultdict(set)
    unparsed = []
    for path, text in files.items():
        if path.name != "pom.xml":
            continue
        try:
            project = ElementTree.fromstring(text)
        except ElementTree.ParseError:
            unparsed.append(path.as_posix())
            continue
        for node in project.iter():
            node.tag = node.tag.split("}")[-1]
        parent_group = project.findtext("parent/groupId")
        group = project.findtext("groupId") or parent_group
        artifact = project.findtext("artifactId")
        if group and artifact and "$" not in group + artifact:
            coordinates[group.strip(), artifact.strip()].append(path.parent)
        for dependency in project.findall("./dependencies/dependency"):
            dep_group = dependency.findtext("groupId", "").strip()
            if dep_group in {"${project.groupId}", "${pom.groupId}"} and group:
                dep_group = group.strip()
            if dep_group in {"${project.parent.groupId}", "${parent.groupId}"} and parent_group:
                dep_group = parent_group.strip()
            references[path.parent].add((dep_group, dependency.findtext("artifactId", "").strip()))
    for module, deps in references.items():
        for dep in deps:
            targets = coordinates[dep]
            if len(targets) == 1 and targets[0] != module:
                edges[module].add(targets[0])
    return sorted(unparsed)


def module_edges(files):
    edges = {p.parent: set() for p in files if p.name in GRADLE | {"pom.xml"}}
    unparsed = maven_edges(files, edges)
    for path, text in files.items():
        if path.name not in GRADLE:
            continue
        base = gradle_root(path.parent, files)
        for match in GRADLE_ITEMS.finditer(text):
            name = match.group(1)
            if not name:
                continue
            target = base.joinpath(*name.split(":"))
            if (target != path.parent and any(target / file in files for file in GRADLE)
                    and gradle_root(target, files) == base):
                edges[path.parent].add(target)
    return edges, unparsed


def impact(files, changed):
    edges, unparsed = module_edges(files)
    path = Path(changed)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError("Expected a project-relative module or file")
    owner = next((p for p in (path, *path.parents) if p in edges), None)
    if owner is None:
        raise ValueError("No owning build found")
    reverse = defaultdict(set)
    for module, dependencies in edges.items():
        for dependency in dependencies:
            reverse[dependency].add(module)
    seen = {owner}
    pending = [owner]
    while pending:
        consumers = reverse[pending.pop()] - seen
        seen.update(consumers)
        pending.extend(consumers)

    def names(paths):
        return sorted(p.as_posix() for p in paths)

    return {"module": owner.as_posix(), "dependencies": names(edges[owner]), "unparsed_builds": unparsed,
            "direct_consumers": names(reverse[owner]), "all_consumers": names(seen - {owner})}
