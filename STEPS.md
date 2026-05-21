# Project Evolution and Refactoring Steps

This document tracks the evolution of the **Text to Voice** project, from initial scripts to a decoupled Clean Architecture.

## Phase 1: Initial Setup (Completed)
- [x] Configure environment with `edge-tts`.
- [x] Create initial `generate_ai_audio.py` for direct generation.
- [x] Extract text content from documents for processing.

## Phase 2: Architectural Refactoring (Completed)
The goal was to move from a script-based approach to a well-structured, decoupled architecture.

### 2.1 Domain Layer
- Created pure entities in `domain/entities.py`.
- Removed all infrastructure details (like `Path` objects or filename logic) from the domain.
- `GeneratedAudio` now uses an abstract `uri` instead of a physical path.

### 2.2 Application Layer
- Defined **Ports** (interfaces) for external concerns:
    - `DocumentRepository`: For loading source text.
    - `SpeechSynthesizer`: For the TTS engine.
    - `AudioStorage`: For managing where and how audio is saved.
- Implemented **Use Cases** that only depend on these ports, making the logic testable and agnostic of the storage mechanism.

### 2.3 Infrastructure Layer
- Implemented **Adapters**:
    - `FileSystemDocumentRepository`: Loads `.md`, `.txt`, and `.json` files.
    - `EdgeTtsSpeechSynthesizer`: Connects to Microsoft Edge TTS.
    - `FileSystemAudioStorage`: Handles local file storage and directory management.

### 2.4 Presentation Layer
- Built a robust CLI in `presentation/cli.py`.
- Implemented a **Composition Root** in `presentation/composition.py` for dependency injection.

## Phase 3: Verification (Completed)
- [x] Verified `list` command displays all available documents.
- [x] Verified `generate` command creates audio files correctly.
- [x] Verified `--test` mode works with the new storage abstraction.

## Current Architecture Benefits
1. **Decoupling**: The core logic doesn't know about the filesystem. You can swap the local disk for AWS S3 or Google Cloud Storage by implementing a new `AudioStorage` adapter.
2. **Extensibility**: Adding new document formats only requires updating the `DocumentRepository` adapter.
3. **Maintainability**: Clear separation of concerns makes it easy to locate and fix bugs or add features.

---
*Updated: 2026-05-21*
