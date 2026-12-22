"""Read and write the simple scalar YAML frontmatter used by research ledgers."""

import json
import re

_FENCE = re.compile(r"^---[ \t]*(?:\r?\n|\Z)", re.MULTILINE)
_KEY = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")


def split(text: str) -> tuple[str, str]:
    """Return frontmatter text and the document body."""
    text = text.removeprefix("\ufeff")
    opening = _FENCE.match(text)
    if opening is None:
        raise ValueError("document has no frontmatter")
    closing = _FENCE.search(text, opening.end())
    if closing is None:
        raise ValueError("frontmatter is not terminated")
    return text[opening.end():closing.start()], text[closing.end():]


def load(text: str) -> dict[str, str]:
    """Parse a flat mapping of YAML scalar fields used by the claims ledger."""
    fields: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, raw = line.partition(":")
        key = key.strip()
        raw = raw.strip()
        if not separator or not _KEY.fullmatch(key) or not raw:
            raise ValueError("frontmatter must contain simple key-value fields")
        if raw.startswith('"'):
            try:
                value = json.loads(raw)
            except json.JSONDecodeError as error:
                raise ValueError(str(error)) from error
            if not isinstance(value, str):
                raise ValueError("frontmatter values must be scalar strings")
        elif raw.startswith("'") and raw.endswith("'"):
            value = raw[1:-1].replace("''", "'")
        else:
            value = raw
        fields[key] = value
    return fields


def dump(fields: dict[str, object]) -> str:
    """Serialize ledger fields as a YAML mapping with JSON-escaped strings."""
    lines = ["---"]
    for key, value in fields.items():
        if not _KEY.fullmatch(key):
            raise ValueError(f"invalid frontmatter key: {key}")
        lines.append(f"{key}: {json.dumps(str(value), ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines) + "\n"
