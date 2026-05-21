from pathlib import Path
from typing import Protocol

from text_to_voice.domain.entities import VoiceProfile


class SpeechSynthesizer(Protocol):
    """Port: convert text to an audio file."""

    async def synthesize(
        self,
        text: str,
        voice: VoiceProfile,
        output_path: Path,
    ) -> None:
        ...
