#!/usr/bin/env python3
"""Entry point for the text-to-voice CLI."""

import sys
from pathlib import Path

# Allow running without package install: python main.py ...
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from text_to_voice.presentation.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
