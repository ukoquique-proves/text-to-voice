import argparse
import asyncio
import sys
from pathlib import Path

from text_to_voice.domain.exceptions import DocumentNotFoundError, TextToVoiceError
from text_to_voice.presentation.composition import build_container


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="text-to-voice",
        description="Convert documents in documents/ to speech audio (MP3).",
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        default=None,
        help="Project root (default: auto-detected)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List documents available for generation")

    generate_parser = subparsers.add_parser("generate", help="Generate audio from document(s)")
    generate_parser.add_argument(
        "document_id",
        nargs="?",
        help="Document id (from frontmatter or filename). Omit with --all.",
    )
    generate_parser.add_argument(
        "--all",
        action="store_true",
        help="Generate audio for every document",
    )
    generate_parser.add_argument(
        "--test",
        action="store_true",
        help="Use a short text sample (fast smoke test)",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    container = build_container(args.project_root)

    try:
        if args.command == "list":
            return _cmd_list(container)
        if args.command == "generate":
            return asyncio.run(_cmd_generate(container, args))
    except DocumentNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except TextToVoiceError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    parser.print_help()
    return 1


def _cmd_list(container) -> int:
    documents = container.list_documents.execute()
    if not documents:
        print("No documents found. Add .md, .txt, or .json files under documents/")
        return 0

    print(f"{'ID':<24} {'VOICE':<28} TITLE")
    print("-" * 80)
    for doc in documents:
        print(
            f"{doc.id:<24} {str(doc.voice):<28} {doc.title}"
        )
    print(f"\n{len(documents)} document(s) in {container.config.documents_dir}")
    return 0


async def _cmd_generate(container, args) -> int:
    test_mode = getattr(args, "test", False)
    generate = container.generate_audio

    if args.all:
        results = await generate.execute_all(test_mode=test_mode)
        for result in results:
            _print_generated(result, test_mode)
        out_dir = (
            container.config.test_output_dir
            if test_mode
            else container.config.output_dir
        )
        print(f"\nDone: {len(results)} file(s) in {out_dir}")
        return 0

    if not args.document_id:
        print("Error: provide document_id or use --all", file=sys.stderr)
        return 1

    result = await generate.execute_one(args.document_id, test_mode=test_mode)
    _print_generated(result, test_mode)
    return 0


def _print_generated(result, test_mode: bool) -> None:
    suffix = " (test sample)" if test_mode else ""
    print(f"[{result.document.id}] {result.document.title}{suffix}")
    print(f"  -> {result.uri}")
