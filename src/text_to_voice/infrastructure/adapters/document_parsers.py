import json
import re
from pathlib import Path
from typing import Any

from text_to_voice.infrastructure.adapters.frontmatter import parse_frontmatter


def parse_text_document(raw: str, *, is_markdown: bool = False) -> tuple[dict[str, str], str]:
    """Parse .md / .txt with optional YAML frontmatter."""
    parsed = parse_frontmatter(raw)
    metadata = dict(parsed.metadata)
    content = _normalize_markdown_body(parsed.body, strip_markdown_headers=is_markdown)
    return metadata, content


def parse_json_document(raw: str) -> tuple[dict[str, str], str]:
    """Parse .json documents (transcription export or plain text JSON)."""
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("JSON root must be an object")

    metadata = _extract_json_metadata(data)
    content = _extract_json_content(data)
    if not content.strip():
        raise ValueError("No speakable text found in JSON")

    return metadata, content


def _extract_json_metadata(data: dict[str, Any]) -> dict[str, str]:
    metadata: dict[str, str] = {}

    nested = data.get("meta")
    if isinstance(nested, dict):
        for key, value in nested.items():
            if isinstance(value, str):
                metadata[key] = value

    for key in ("id", "title", "voice", "output"):
        value = data.get(key)
        if isinstance(value, str):
            metadata[key] = value

    language = data.get("language")
    if isinstance(language, str) and "voice" not in metadata:
        metadata["language"] = language

    return metadata


def _extract_json_content(data: dict[str, Any]) -> str:
    if isinstance(data.get("text"), str):
        return data["text"].strip()
    if isinstance(data.get("content"), str):
        return data["content"].strip()

    segments = data.get("segments")
    if isinstance(segments, list):
        return _text_from_segments(segments)

    raise ValueError(
        "JSON must contain 'segments' (with 'text'), or a top-level 'text' / 'content' field"
    )


def _text_from_segments(segments: list[Any]) -> str:
    parts: list[str] = []
    for segment in segments:
        if not isinstance(segment, dict):
            continue
        text = segment.get("text")
        if isinstance(text, str):
            cleaned = text.strip()
            if cleaned:
                parts.append(cleaned)
    return " ".join(parts)


def _normalize_markdown_body(body: str, *, strip_markdown_headers: bool) -> str:
    if not strip_markdown_headers:
        return body.strip()

    lines: list[str] = []
    for line in body.splitlines():
        if re.match(r"^#{1,6}\s+", line):
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def resolve_voice(metadata: dict[str, str], default_voice: str) -> str:
    if metadata.get("voice"):
        return metadata["voice"]

    language = metadata.get("language", "").lower()
    if language.startswith("en"):
        return "en-US-GuyNeural"
    if language.startswith("es"):
        return "es-ES-AlvaroNeural"

    return default_voice
