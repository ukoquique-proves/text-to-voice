from pathlib import Path

import edge_tts

from text_to_voice.domain.entities import VoiceProfile


class EdgeTtsSpeechSynthesizer:
    """Edge TTS adapter implementing the speech synthesizer port."""

    async def synthesize(
        self,
        text: str,
        voice: VoiceProfile,
        output_path: Path,
    ) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        communicate = edge_tts.Communicate(text, str(voice))
        await communicate.save(str(output_path))
