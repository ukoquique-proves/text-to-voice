from dataclasses import dataclass
from pathlib import Path

from text_to_voice.application.use_cases.generate_audio import GenerateAudioUseCase
from text_to_voice.application.use_cases.list_documents import ListDocumentsUseCase
from text_to_voice.infrastructure.adapters.edge_tts_synthesizer import EdgeTtsSpeechSynthesizer
from text_to_voice.infrastructure.adapters.filesystem_audio_storage import FileSystemAudioStorage
from text_to_voice.infrastructure.adapters.filesystem_document_repository import (
    FileSystemDocumentRepository,
)
from text_to_voice.infrastructure.config import AppConfig


@dataclass(frozen=True)
class ApplicationContainer:
    """Wires infrastructure adapters to application use cases."""

    config: AppConfig
    list_documents: ListDocumentsUseCase
    generate_audio: GenerateAudioUseCase


def build_container(project_root: Path | None = None) -> ApplicationContainer:
    root = project_root or Path(__file__).resolve().parents[3]
    config = AppConfig.from_project_root(root)
    config.ensure_directories()

    document_repository = FileSystemDocumentRepository(
        documents_dir=config.documents_dir,
        default_voice=config.default_voice,
    )
    speech_synthesizer = EdgeTtsSpeechSynthesizer()
    audio_storage = FileSystemAudioStorage(
        output_dir=config.output_dir,
        test_output_dir=config.test_output_dir,
    )

    return ApplicationContainer(
        config=config,
        list_documents=ListDocumentsUseCase(document_repository),
        generate_audio=GenerateAudioUseCase(
            document_repository=document_repository,
            speech_synthesizer=speech_synthesizer,
            audio_storage=audio_storage,
        ),
    )
