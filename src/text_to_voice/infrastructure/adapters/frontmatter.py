"""Parse optional YAML-like frontmatter from document files."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ParsedDocumentFile:
    metadata: dict[str, str]
    body: str


def parse_frontmatter(raw: str) -> ParsedDocumentFile:
    """Split `---` frontmatter block from body. Returns empty metadata if absent."""
    stripped = raw.lstrip("\ufeff")
    if not stripped.startswith("---"):
        return ParsedDocumentFile(metadata={}, body=stripped.strip())

    parts = stripped.split("---", 2)
    if len(parts) < 3:
        return ParsedDocumentFile(metadata={}, body=stripped.strip())

    metadata = _parse_metadata_block(parts[1])
    body = parts[2].strip()
    return ParsedDocumentFile(metadata=metadata, body=body)


def _parse_metadata_block(block: str) -> dict[str, str]:
    metadata: dict[str, str] = {}
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.match(r"^([\w-]+)\s*:\s*(.+)$", line)
        if match:
            key, value = match.group(1), match.group(2).strip()
            if (value.startswith('"') and value.endswith('"')) or (
                value.startswith("'") and value.endswith("'")
            ):
                value = value[1:-1]
            metadata[key] = value
    return metadata
