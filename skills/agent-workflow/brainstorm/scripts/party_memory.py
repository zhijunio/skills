#!/usr/bin/env python3
"""Append-only memory for a party-mode room.

Commands print one JSON line:
  recall   --dir DIR --project-root ROOT --party ID [--allow-external]
  remember --dir DIR --project-root ROOT --party ID --text TEXT [--type TYPE] [--by ROLE] [--allow-external]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


class PartyMemoryError(Exception):
    pass


def memory_path(directory: str, party: str, project_root: str, allow_external: bool = False) -> Path:
    if not party or Path(party).name != party or party in {".", ".."}:
        raise PartyMemoryError(f"--party must be a plain name, got {party!r}")
    root = Path(project_root).expanduser().resolve()
    configured = Path(directory).expanduser()
    if configured.is_absolute() and not allow_external:
        resolved_base = configured.resolve()
        if configured != resolved_base and resolved_base != root:
            raise PartyMemoryError(f"absolute memory directory must not traverse symlinks: {configured}")
        configured = resolved_base
    base = configured if configured.is_absolute() else root / configured
    path = Path(os.path.abspath(base / party / "memory.md"))

    if allow_external:
        return path

    try:
        relative = path.relative_to(root)
    except ValueError as exc:
        raise PartyMemoryError(f"memory path must stay inside project root {root}: {path}") from exc

    current = root
    for part in relative.parts:
        current /= part
        if current.is_symlink():
            raise PartyMemoryError(f"memory path cannot contain symlinks: {current}")

    try:
        resolved = path.resolve()
        resolved.relative_to(root)
    except (OSError, RuntimeError, ValueError) as exc:
        raise PartyMemoryError(f"memory path must stay inside project root {root}: {path}") from exc

    return path


def report(path: Path, include_memory: bool = False) -> int:
    exists = path.is_file()
    text = ""
    try:
        if exists:
            text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise PartyMemoryError(f"cannot read {path}: {exc}") from exc
    payload = {
        "ok": True,
        "path": path.as_posix(),
        "exists": exists,
        "entries": sum(line.startswith("- ") for line in text.splitlines()),
    }
    if include_memory:
        payload["memory"] = text
    print(json.dumps(payload, ensure_ascii=False))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    recall = sub.add_parser("recall")
    recall.add_argument("--dir", required=True)
    recall.add_argument("--party", required=True)
    recall.add_argument("--project-root", required=True)
    recall.add_argument("--allow-external", action="store_true")

    remember = sub.add_parser("remember")
    remember.add_argument("--dir", required=True)
    remember.add_argument("--party", required=True)
    remember.add_argument("--project-root", required=True)
    remember.add_argument("--allow-external", action="store_true")
    remember.add_argument("--text", required=True)
    remember.add_argument("--type")
    remember.add_argument("--by")

    args = parser.parse_args(argv)
    try:
        path = memory_path(args.dir, args.party, args.project_root, args.allow_external)
        if args.command == "recall":
            return report(path, include_memory=True)

        tag = " ".join(part for part in (args.type or "", f"by {args.by}" if args.by else "") if part)
        entry = (f"- ({tag}) " if tag else "- ") + " ".join(args.text.split())
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            needs_newline = path.is_file() and path.stat().st_size > 0 and not path.read_bytes().endswith(b"\n")
            with open(path, "ab") as handle:
                handle.write(("\n" if needs_newline else "").encode() + f"{entry}\n".encode())
        except OSError as exc:
            raise PartyMemoryError(f"cannot write {path}: {exc}") from exc
        return report(path)
    except PartyMemoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="strict")
    raise SystemExit(main())
