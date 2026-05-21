# Text to Voice

Convert text documents to speech audio using [Edge TTS](https://github.com/rany2/edge-tts). Built with **clean architecture** so you can add more documents without changing core logic.

## Project layout

```
text-to-voice/
├── documents/              # Input: add .md / .txt / .json here (one file = one audio)
│   ├── helena_completo.md
│   └── archive/            # Reference files (not synthesized)
├── output/                 # Full generated MP3 files
│   └── test/               # Short samples from `--test` runs only
├── src/text_to_voice/
│   ├── domain/             # Entities (AudioDocument, GeneratedAudio) — Pure Logic
│   ├── application/
│   │   ├── ports/          # Interfaces (DocumentRepository, SpeechSynthesizer, AudioStorage)
│   │   └── use_cases/      # Business logic (GenerateAudio, ListDocuments)
│   ├── infrastructure/
│   │   ├── adapters/       # Implementation (FileSystem, Edge TTS)
│   │   └── config.py       # App configuration
│   └── presentation/       # CLI + Dependency injection (composition.py)
├── main.py                 # CLI entry point
└── requirements.txt
```

### Clean architecture layers

| Layer | Responsibility |
|-------|----------------|
| **Domain** | Pure entities and logic. No dependencies on filesystem or external APIs. |
| **Application** | Orchestrates use cases. Uses **Ports** (Protocols) to interact with outside world. |
| **Infrastructure** | Concrete **Adapters** (Filesystem storage, Edge TTS engine). |
| **Presentation** | Entry points (CLI) and **Composition Root** (wiring everything together). |

To swap storage (e.g., to AWS S3) or TTS provider, implement the corresponding Port and update `composition.py`.

## Quick start

```bash
pip install -r requirements.txt

# List documents
python main.py list

# Quick smoke test (short sample → output/test/)
python main.py generate helena_completo --test

# Full audio generation (→ output/)
python main.py generate helena_completo

# Generate all documents
python main.py generate --all
```

| Mode | Output folder | Example |
|------|---------------|---------|
| `--test` | `output/test/` | `output/test/Helena_completo.mp3` |
| normal | `output/` | `output/Helena_completo.mp3` |

## Add a new document

1. Create `documents/my_story.md`:

```markdown
---
id: my_story
title: My Story
voice: es-ES-AlvaroNeural
output: my_story.mp3
---

Your narration text here...
```

2. `python main.py list`
3. `python main.py generate my_story --test`
4. `python main.py generate my_story`

See [documents/README.md](documents/README.md) for details.

## Legacy script

`generate_ai_audio.py` still works and runs `main.py generate helena_completo`.

## Notes

- Audio files (`.mp3`) are gitignored. Store or share them separately.
- `documents/archive/` holds historical transcriptions; those files are not synthesized.
- `STEPS.md` is kept as a historical workflow reference.

## Tools

- **Edge TTS** — Microsoft neural TTS
- **Python 3.10+**
