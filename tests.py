"""
Tests for texttomp3m4a multilingual text-to-speech converter.
"""

import os
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from texttomp3m4a import SUPPORTED_LANGUAGES, text_to_audio


class TestSupportedLanguages(unittest.TestCase):
    """Tests for the SUPPORTED_LANGUAGES dictionary."""

    def test_contains_vietnamese(self):
        self.assertIn("vi", SUPPORTED_LANGUAGES)

    def test_contains_english(self):
        self.assertIn("en", SUPPORTED_LANGUAGES)

    def test_common_languages_present(self):
        for code in ("fr", "es", "de", "ja", "ko", "zh", "ru", "ar"):
            with self.subTest(lang=code):
                self.assertIn(code, SUPPORTED_LANGUAGES)

    def test_values_are_non_empty_strings(self):
        for code, name in SUPPORTED_LANGUAGES.items():
            with self.subTest(lang=code):
                self.assertIsInstance(name, str)
                self.assertTrue(len(name) > 0)


class TestTextToAudio(unittest.TestCase):
    """Tests for the text_to_audio() function."""

    def _mock_tts(self):
        mock = MagicMock()
        mock.save = MagicMock()
        return mock

    def test_empty_text_raises_value_error(self):
        with self.assertRaises(ValueError):
            text_to_audio("", "vi", "out.mp3")

    def test_whitespace_only_raises_value_error(self):
        with self.assertRaises(ValueError):
            text_to_audio("   ", "en", "out.mp3")

    def test_unsupported_language_raises_value_error(self):
        with self.assertRaises(ValueError):
            text_to_audio("Hello", "xx", "out.mp3")

    def test_unsupported_extension_raises_value_error(self):
        with self.assertRaises(ValueError):
            text_to_audio("Hello", "en", "out.wav")

    @patch("texttomp3m4a.gTTS")
    def test_mp3_output(self, mock_gtts_cls):
        mock_tts = self._mock_tts()
        mock_gtts_cls.return_value = mock_tts

        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
            out = f.name

        try:
            result = text_to_audio("Xin chào", "vi", out)
            self.assertEqual(result, out)
            mock_gtts_cls.assert_called_once_with(text="Xin chào", lang="vi", slow=False)
            mock_tts.save.assert_called_once_with(out)
        finally:
            if os.path.exists(out):
                os.unlink(out)

    @patch("texttomp3m4a.gTTS")
    def test_m4a_output(self, mock_gtts_cls):
        mock_tts = self._mock_tts()
        mock_gtts_cls.return_value = mock_tts

        with tempfile.NamedTemporaryFile(suffix=".m4a", delete=False) as f:
            out = f.name

        try:
            result = text_to_audio("Hello world", "en", out)
            self.assertEqual(result, out)
            mock_tts.save.assert_called_once_with(out)
        finally:
            if os.path.exists(out):
                os.unlink(out)

    @patch("texttomp3m4a.gTTS")
    def test_slow_flag_passed_to_gtts(self, mock_gtts_cls):
        mock_tts = self._mock_tts()
        mock_gtts_cls.return_value = mock_tts

        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
            out = f.name

        try:
            text_to_audio("Bonjour", "fr", out, slow=True)
            mock_gtts_cls.assert_called_once_with(text="Bonjour", lang="fr", slow=True)
        finally:
            if os.path.exists(out):
                os.unlink(out)


class TestFlaskApp(unittest.TestCase):
    """Integration tests for the Flask web application."""

    def setUp(self):
        import app as flask_app
        flask_app.app.config["TESTING"] = True
        self.client = flask_app.app.test_client()

    def test_index_returns_200(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)

    def test_index_contains_language_options(self):
        resp = self.client.get("/")
        html = resp.data.decode("utf-8")
        self.assertIn("vi", html)
        self.assertIn("en", html)

    def test_languages_endpoint_returns_json(self):
        resp = self.client.get("/languages")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertIn("vi", data)
        self.assertIn("en", data)

    def test_convert_empty_text_returns_400(self):
        resp = self.client.post("/convert", data={"text": "", "lang": "vi", "format": "mp3"})
        self.assertEqual(resp.status_code, 400)

    def test_convert_unsupported_language_returns_400(self):
        resp = self.client.post(
            "/convert", data={"text": "hello", "lang": "xx", "format": "mp3"}
        )
        self.assertEqual(resp.status_code, 400)

    def test_convert_unsupported_format_returns_400(self):
        resp = self.client.post(
            "/convert", data={"text": "hello", "lang": "en", "format": "wav"}
        )
        self.assertEqual(resp.status_code, 400)

    @patch("app.gTTS")
    def test_convert_mp3_success(self, mock_gtts_cls):
        import io as _io
        mock_tts = MagicMock()
        mock_tts.write_to_fp = lambda fp: fp.write(b"fake-mp3-data")
        mock_gtts_cls.return_value = mock_tts

        resp = self.client.post(
            "/convert", data={"text": "Xin chào", "lang": "vi", "format": "mp3"}
        )
        self.assertEqual(resp.status_code, 200)
        self.assertIn("audio", resp.content_type)


if __name__ == "__main__":
    unittest.main()
