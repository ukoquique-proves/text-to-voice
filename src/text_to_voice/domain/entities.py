from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class VoiceProfile:
    """TTS voice identifier (e.g. Edge TTS voice name)."""

    name: str

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class AudioDocument:
    """A text source ready to be synthesized into audio."""

    id: str
    title: str
    content: str
    voice: VoiceProfile

    @property
    def speech_text(self) -> str:
        return self.content.strip()


@dataclass(frozen=True)
class GeneratedAudio:
    """Result of a successful text-to-speech generation."""

    document: AudioDocument
    uri: str
