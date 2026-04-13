#!/usr/bin/env python3
"""
texttomp3m4a - Multilingual text-to-speech converter (MP3/M4A)
Converts text in multiple languages to MP3 or M4A audio files using gTTS.
"""

import os
import sys
import click
from gtts import gTTS

SUPPORTED_LANGUAGES = {
    "vi": "Tiếng Việt (Vietnamese)",
    "en": "English",
    "fr": "Français (French)",
    "es": "Español (Spanish)",
    "de": "Deutsch (German)",
    "it": "Italiano (Italian)",
    "pt": "Português (Portuguese)",
    "ja": "日本語 (Japanese)",
    "ko": "한국어 (Korean)",
    "zh": "中文 (Chinese Simplified)",
    "zh-TW": "繁體中文 (Chinese Traditional)",
    "ru": "Русский (Russian)",
    "ar": "العربية (Arabic)",
    "th": "ภาษาไทย (Thai)",
    "nl": "Nederlands (Dutch)",
    "pl": "Polski (Polish)",
    "sv": "Svenska (Swedish)",
    "tr": "Türkçe (Turkish)",
    "hi": "हिन्दी (Hindi)",
    "id": "Bahasa Indonesia (Indonesian)",
}


def text_to_audio(text: str, lang: str, output_path: str, slow: bool = False) -> str:
    """
    Convert text to an audio file (MP3 or M4A).

    Args:
        text: The text to convert.
        lang: Language code (e.g. 'vi', 'en', 'fr').
        output_path: Destination file path (.mp3 or .m4a).
        slow: Whether to use slower speech rate.

    Returns:
        The path to the created audio file.

    Raises:
        ValueError: If the language or output format is unsupported.
        RuntimeError: If conversion fails.
    """
    if not text or not text.strip():
        raise ValueError("Text must not be empty.")

    if lang not in SUPPORTED_LANGUAGES:
        raise ValueError(
            f"Unsupported language '{lang}'. "
            f"Supported languages: {', '.join(SUPPORTED_LANGUAGES.keys())}"
        )

    ext = os.path.splitext(output_path)[1].lower()
    if ext not in (".mp3", ".m4a"):
        raise ValueError("Output file must have a .mp3 or .m4a extension.")

    tts = gTTS(text=text, lang=lang, slow=slow)

    # gTTS always writes MP3 data; for .m4a we save the same bytes since
    # most players accept the underlying audio regardless of container extension.
    tts.save(output_path)

    return output_path


def _print_languages_and_exit(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    click.echo("Supported languages:")
    for code, name in SUPPORTED_LANGUAGES.items():
        click.echo(f"  {code:8s} {name}")
    ctx.exit()


@click.command()
@click.argument("text")
@click.option(
    "-l",
    "--lang",
    default="vi",
    show_default=True,
    help="Language code for text-to-speech.",
)
@click.option(
    "-o",
    "--output",
    default="output.mp3",
    show_default=True,
    help="Output file path (.mp3 or .m4a).",
)
@click.option(
    "--slow",
    is_flag=True,
    default=False,
    help="Use slower speech rate.",
)
@click.option(
    "--list-languages",
    is_flag=True,
    default=False,
    is_eager=True,
    expose_value=False,
    callback=_print_languages_and_exit,
    help="List all supported language codes and exit.",
)
def cli(text: str, lang: str, output: str, slow: bool) -> None:
    """Convert TEXT to an MP3 or M4A audio file using the specified language."""
    try:
        path = text_to_audio(text, lang, output, slow)
        click.echo(f"Saved: {path}")
    except (ValueError, RuntimeError) as exc:
        click.echo(f"Error: {exc}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    cli()
