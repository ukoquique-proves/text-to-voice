import json
from pathlib import Path

from text_to_voice.domain.entities import AudioDocument, VoiceProfile
from text_to_voice.domain.exceptions import DocumentNotFoundError, TextToVoiceError
from text_to_voice.infrastructure.adapters.document_parsers import (
    parse_json_document,
    parse_text_document,
    resolve_voice,
)

SUPPORTED_EXTENSIONS = {".md", ".txt", ".json"}
ARCHIVE_DIR_NAME = "archive"
README_NAME = "README.md"


class FileSystemDocumentRepository:
    """Load documents from `documents/` (.md, .txt, .json)."""

    def __init__(
        self,
        documents_dir: Path,
        default_voice: str,
    ) -> None:
        self._documents_dir = documents_dir
        self._default_voice = default_voice
        self._cache: dict[str, AudioDocument] | None = None

    def list_all(self) -> list[AudioDocument]:
        return sorted(self._load_all().values(), key=lambda doc: doc.id)

    def get_by_id(self, document_id: str) -> AudioDocument:
        documents = self._load_all()
        if document_id not in documents:
            raise DocumentNotFoundError(document_id)
        return documents[document_id]

    def _load_all(self) -> dict[str, AudioDocument]:
        if self._cache is not None:
            return self._cache

        documents: dict[str, AudioDocument] = {}
        if not self._documents_dir.is_dir():
            self._cache = documents
            return documents

        for path in sorted(self._documents_dir.rglob("*")):
            if not self._is_document_file(path):
                continue
            try:
                document = self._parse_file(path)
            except (ValueError, json.JSONDecodeError, OSError) as exc:
                raise TextToVoiceError(f"Failed to load {path.name}: {exc}") from exc
            documents[document.id] = document

        self._cache = documents
        return documents

    def _is_document_file(self, path: Path) -> bool:
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            return False
        if path.name.upper() == README_NAME.upper():
            return False
        if ARCHIVE_DIR_NAME in path.parts:
            return False
        return True

    def _parse_file(self, path: Path) -> AudioDocument:
        raw = path.read_text(encoding="utf-8")
        suffix = path.suffix.lower()

        if suffix == ".json":
            metadata, content = parse_json_document(raw)
        else:
            metadata, content = parse_text_document(raw, is_markdown=suffix == ".md")

        doc_id = metadata.get("id") or path.stem
        title = metadata.get("title") or _title_from_filename(path.stem)
        voice_name = resolve_voice(metadata, self._default_voice)
        output_name = metadata.get("output") or f"{doc_id}.mp3"

        return AudioDocument(
            id=doc_id,
            title=title,
            content=content,
            voice=VoiceProfile(voice_name),
        )


def _title_from_filename(stem: str) -> str:
    return stem.replace("_", " ").replace("-", " ").title()
