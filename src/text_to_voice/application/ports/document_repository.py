from typing import Protocol

from text_to_voice.domain.entities import AudioDocument


class DocumentRepository(Protocol):
    """Port: load audio-ready documents from persistent storage."""

    def list_all(self) -> list[AudioDocument]:
        ...

    def get_by_id(self, document_id: str) -> AudioDocument:
        ...
