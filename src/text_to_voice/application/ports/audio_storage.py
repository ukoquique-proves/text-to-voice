from typing import Protocol
from pathlib import Path

from text_to_voice.domain.entities import AudioDocument


class AudioStorage(Protocol):
    """Port: manage storage of generated audio."""

    def get_save_path(self, document: AudioDocument, *, test_mode: bool = False) -> Path:
        """Get the filesystem path to save the audio to."""
        ...

    def get_uri(self, document: AudioDocument, *, test_mode: bool = False) -> str:
        """Get the public/abstract URI for the stored audio."""
        ...
