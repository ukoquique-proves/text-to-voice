# Documents

Place text sources here. Each file becomes one audio output.

## Supported formats

- `.md` — Markdown (optional YAML frontmatter; `#` headings are stripped from speech)
- `.txt` — Plain text (optional frontmatter)
- `.json` — Transcription export or plain JSON (see below)

Files in `archive/` are ignored. `README.md` is ignored.

## JSON transcription format

Whisper-style exports with a `segments` array are supported:

```json
{
  "language": "en",
  "duration_sec": 4719.3,
  "segments": [
    { "start": 0.0, "end": 12.0, "text": "First sentence." },
    { "start": 12.0, "end": 16.2, "text": "Second sentence." }
  ]
}
```

Segment texts are joined in order for narration. Optional metadata at the root or under `"meta"`:

```json
{
  "id": "my_book",
  "title": "My Audiobook",
  "voice": "en-US-GuyNeural",
  "output": "my_book.mp3",
  "language": "en",
  "segments": [ ... ]
}
```

If `voice` is omitted, `language: en` uses `en-US-GuyNeural`; `language: es` uses `es-ES-AlvaroNeural`.

Plain JSON with a top-level `"text"` or `"content"` string is also supported.

## Frontmatter (optional)

```yaml
---
id: my_document
title: My Document Title
voice: es-ES-AlvaroNeural
output: my_document.mp3
---
```

| Field | Required | Description |
|-------|----------|-------------|
| `id` | No | Unique id (defaults to filename without extension) |
| `title` | No | Display title |
| `voice` | No | Edge TTS voice (default: `es-ES-AlvaroNeural`) |
| `output` | No | Output MP3 filename (default: `{id}.mp3`) |

## Add a new document

1. Create `documents/your_name.md` with frontmatter and narration text.
2. Run `python main.py list` to verify it is detected.
3. Run `python main.py generate your_name --test` for a quick check.
4. Run `python main.py generate your_name` for the full audio.

## Example

See `helena_completo.md`.
