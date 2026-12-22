#!/usr/bin/env python3
"""Resolve party-mode roles and rooms without a framework-specific runtime.

The shipped configuration lives beside the skill in ``assets/parties.toml``.
Projects may override it with ``docs/party-mode/parties.toml`` or an explicit
``--config`` file. Matching role and party ids replace the shipped entry;
unmatched entries are appended.

Examples:
  python3 resolve_party.py --skill-root S --project-root P
  python3 resolve_party.py --skill-root S --project-root P --party code-review-crew
  python3 resolve_party.py --skill-root S --project-root P --list-groups
  python3 resolve_party.py --skill-root S --project-root P --check-codes architect reviewer
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python version guard
    sys.stderr.write("error: Python 3.11+ is required (tomllib).\n")
    raise SystemExit(3)


def read_toml(path: Path) -> dict[str, Any]:
    try:
        with path.open("rb") as handle:
            value = tomllib.load(handle)
    except FileNotFoundError:
        return {}
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"configuration root must be a table: {path}")
    return value


def merge_tables(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    """Merge settings and keyed role/party tables without mutating inputs."""
    result: dict[str, Any] = dict(base)
    settings = base.get("settings", {}) or {}
    overrides = override.get("settings", {}) or {}
    if not isinstance(settings, dict) or not isinstance(overrides, dict):
        raise ValueError("settings must be a table")
    settings = dict(settings)
    settings.update(overrides)
    result["settings"] = settings

    for section in ("roles", "parties"):
        entries = base.get(section, {}) or {}
        overrides = override.get(section, {}) or {}
        if not isinstance(entries, dict) or not isinstance(overrides, dict):
            raise ValueError(f"{section} must be a table")
        entries = dict(entries)
        for key, value in overrides.items():
            previous = entries.get(key)
            if isinstance(previous, dict) and isinstance(value, dict):
                merged = dict(previous)
                merged.update(value)
                entries[key] = merged
            else:
                entries[key] = value
        result[section] = entries
    return result


def config_paths(skill_root: Path, project_root: Path, explicit: str | None) -> list[Path]:
    paths = [skill_root / "assets" / "parties.toml"]
    if explicit:
        paths.append(Path(explicit).expanduser())
    else:
        paths.append(project_root / "docs" / "party-mode" / "parties.toml")
    return paths


def load_config(skill_root: Path, project_root: Path, explicit: str | None) -> tuple[dict[str, Any], list[str]]:
    config: dict[str, Any] = {"settings": {}, "roles": {}, "parties": {}}
    loaded: list[str] = []
    for index, path in enumerate(config_paths(skill_root, project_root, explicit)):
        if not path.is_file():
            continue
        try:
            config = merge_tables(config, read_toml(path))
        except ValueError as exc:
            if index == 0:
                raise
            print(
                f"warning: ignoring invalid project configuration {path}: {exc}; using the available built-in configuration",
                file=sys.stderr,
            )
            continue
        loaded.append(str(path))
    return config, loaded


def normalise_role(role_id: str, value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        return {"id": role_id, "name": role_id, "persona": str(value)}
    role = dict(value)
    role["id"] = role_id
    role.setdefault("name", role_id)
    role.setdefault("icon", "")
    role.setdefault("title", "")
    role.setdefault("persona", "")
    return role


def normalise_party(party_id: str, value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        return {"id": party_id, "name": party_id, "scene": str(value), "members": [], "_open_cast": False}
    party = dict(value)
    party["id"] = party_id
    party.setdefault("name", party_id)
    party.setdefault("scene", "")
    party["_open_cast"] = "members" not in value
    party.setdefault("members", [])
    party.setdefault("memory", False)
    return party


def resolve(config: dict[str, Any], requested: str | None) -> tuple[dict[str, Any], list[str]]:
    raw_roles = config.get("roles", {}) or {}
    raw_parties = config.get("parties", {}) or {}
    roles = {role_id: normalise_role(role_id, value) for role_id, value in raw_roles.items()}
    parties = {party_id: normalise_party(party_id, value) for party_id, value in raw_parties.items()}
    problems: list[str] = []

    party_id = requested or (config.get("settings", {}) or {}).get("default_party")
    if not party_id:
        party_id = next(iter(parties), "")
    selected = parties.get(party_id)
    if selected is None:
        problems.append(f"unknown party: {party_id}")
        selected = {"id": party_id, "name": party_id, "scene": "", "members": [], "memory": False}

    member_ids = selected.get("members", []) or []
    if not isinstance(member_ids, list):
        problems.append(f"party {party_id!r} members must be an array")
        member_ids = []
    selected_roles: list[dict[str, Any]] = []
    for member_id in member_ids:
        if not isinstance(member_id, str):
            problems.append(f"party {party_id!r} contains a non-string member")
            continue
        role = roles.get(member_id)
        if role is None:
            problems.append(f"party {party_id!r} references unknown role: {member_id}")
            continue
        selected_roles.append(role)

    settings = dict(config.get("settings", {}) or {})
    settings.setdefault("mode", "session")
    settings.setdefault("max_voices_per_round", 3)
    settings.setdefault("memory", False)
    settings.setdefault("memory_dir", "docs/party-mode/memories")
    settings.setdefault("output_dir", "docs/party-mode")
    selected = dict(selected)
    selected["roles"] = selected_roles
    selected["open_cast"] = bool(selected.get("_open_cast", False))
    selected.pop("_open_cast", None)
    if selected["open_cast"]:
        selected["roles"] = []
    selected["memory_enabled"] = bool(selected.get("memory", settings["memory"]))
    return {
        "ok": not problems,
        "party": selected,
        "groups": [
            {
                "id": party["id"],
                "name": party.get("name", party["id"]),
                "size": len(party.get("members", []) or []),
                "open_cast": bool(party.get("_open_cast", False)),
            }
            for party in parties.values()
        ],
        "settings": settings,
        "roles": list(roles.values()),
        "problems": problems,
    }, problems


def find_codes(config: dict[str, Any], values: list[str]) -> list[dict[str, Any]]:
    roles = config.get("roles", {}) or {}
    index: dict[str, str] = {}
    for role_id, role in roles.items():
        index[role_id.lower()] = role_id
        if isinstance(role, dict) and role.get("name"):
            index[str(role["name"]).lower()] = role_id
    return [
        {"requested": value, "match": index.get(value.lower()), "collision": index.get(value.lower()) is not None}
        for value in values
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill-root", required=True, type=Path)
    parser.add_argument("--project-root", required=True, type=Path)
    parser.add_argument("--config", help="explicit project override TOML")
    parser.add_argument("--party", "--group", dest="party")
    parser.add_argument("--list-groups", action="store_true")
    parser.add_argument("--check-codes", nargs="+")
    parser.add_argument("--all", action="store_true", help="include all roles and parties in the JSON")
    args = parser.parse_args(argv)

    try:
        config, loaded = load_config(args.skill_root.resolve(), args.project_root.resolve(), args.config)
        if args.check_codes:
            print(json.dumps({"ok": True, "config": loaded, "collisions": find_codes(config, args.check_codes)}, ensure_ascii=False))
            return 0

        resolved, problems = resolve(config, args.party)
        resolved["config"] = loaded
        if args.list_groups:
            print(json.dumps({"ok": not problems, "config": loaded, "groups": resolved["groups"], "problems": problems}, ensure_ascii=False))
            return 0 if not problems else 1

        if not args.all:
            resolved.pop("roles", None)
            resolved.pop("groups", None)
        print(json.dumps(resolved, ensure_ascii=False, indent=2))
        return 0 if not problems else 1
    except ValueError as exc:
        print(json.dumps({"ok": False, "problems": [str(exc)]}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
