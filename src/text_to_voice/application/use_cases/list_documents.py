from text_to_voice.application.ports.document_repository import DocumentRepository
from text_to_voice.domain.entities import AudioDocument


class ListDocumentsUseCase:
    """List all documents available for audio generation."""

    def __init__(self, document_repository: DocumentRepository) -> None:
        self._documents = document_repository

    def execute(self) -> list[AudioDocument]:
        return self._documents.list_all()
