class TextToVoiceError(Exception):
    """Base error for the text-to-voice application."""


class DocumentNotFoundError(TextToVoiceError):
    """Raised when a requested document id does not exist."""

    def __init__(self, document_id: str) -> None:
        self.document_id = document_id
        super().__init__(f"Document not found: {document_id}")
