from text_to_voice.application.ports.audio_storage import AudioStorage
from text_to_voice.application.ports.document_repository import DocumentRepository
from text_to_voice.application.ports.speech_synthesizer import SpeechSynthesizer
from text_to_voice.domain.entities import AudioDocument, GeneratedAudio

TEST_SAMPLE_CHARS = 120


class GenerateAudioUseCase:
    """Generate audio files from one or more documents."""

    def __init__(
        self,
        document_repository: DocumentRepository,
        speech_synthesizer: SpeechSynthesizer,
        audio_storage: AudioStorage,
    ) -> None:
        self._documents = document_repository
        self._synthesizer = speech_synthesizer
        self._storage = audio_storage

    async def execute_one(
        self,
        document_id: str,
        *,
        test_mode: bool = False,
    ) -> GeneratedAudio:
        document = self._resolve_document(document_id)
        text = self._text_for_generation(document, test_mode=test_mode)

        save_path = self._storage.get_save_path(document, test_mode=test_mode)
        uri = self._storage.get_uri(document, test_mode=test_mode)

        await self._synthesizer.synthesize(text, document.voice, save_path)
        return GeneratedAudio(document=document, uri=uri)

    async def execute_all(self, *, test_mode: bool = False) -> list[GeneratedAudio]:
        results: list[GeneratedAudio] = []
        for document in self._documents.list_all():
            result = await self.execute_one(document.id, test_mode=test_mode)
            results.append(result)
        return results

    def _resolve_document(self, document_id: str) -> AudioDocument:
        return self._documents.get_by_id(document_id)

    @staticmethod
    def _text_for_generation(document: AudioDocument, *, test_mode: bool) -> str:
        text = document.speech_text
        if not test_mode:
            return text
        if len(text) <= TEST_SAMPLE_CHARS:
            return text
        return text[:TEST_SAMPLE_CHARS].rsplit(" ", 1)[0] + "."
