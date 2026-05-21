#!/usr/bin/env python3
"""
Legacy entry point — delegates to the clean-architecture CLI.

Prefer:
  python main.py generate helena_completo
"""

import subprocess
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parent
    cmd = [sys.executable, str(root / "main.py"), "generate", "helena_completo", *sys.argv[1:]]
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main())
