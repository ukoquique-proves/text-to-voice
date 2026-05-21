from pathlib import Path

from text_to_voice.domain.entities import AudioDocument


class FileSystemAudioStorage:
    """Stores audio files in the local filesystem."""

    def __init__(self, output_dir: Path, test_output_dir: Path) -> None:
        self._output_dir = output_dir
        self._test_output_dir = test_output_dir

    def get_save_path(self, document: AudioDocument, *, test_mode: bool = False) -> Path:
        base_dir = self._test_output_dir if test_mode else self._output_dir
        base_dir.mkdir(parents=True, exist_ok=True)
        return base_dir / f"{document.id}.mp3"

    def get_uri(self, document: AudioDocument, *, test_mode: bool = False) -> str:
        path = self.get_save_path(document, test_mode=test_mode)
        return str(path)
