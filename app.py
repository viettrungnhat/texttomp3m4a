"""
Flask web application for multilingual text-to-MP3/M4A conversion.
"""

import io
import os
from flask import Flask, render_template, request, send_file, jsonify
from gtts import gTTS
from texttomp3m4a import SUPPORTED_LANGUAGES, text_to_audio

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024  # 1 MB max request size


@app.route("/")
def index():
    return render_template("index.html", languages=SUPPORTED_LANGUAGES)


@app.route("/convert", methods=["POST"])
def convert():
    """Convert submitted text to audio and return it as a downloadable file."""
    text = request.form.get("text", "").strip()
    lang = request.form.get("lang", "vi")
    fmt = request.form.get("format", "mp3").lower()
    slow = request.form.get("slow") == "true"

    if not text:
        return jsonify({"error": "Text must not be empty."}), 400

    if lang not in SUPPORTED_LANGUAGES:
        return jsonify({"error": f"Unsupported language: {lang}"}), 400

    if fmt not in ("mp3", "m4a"):
        return jsonify({"error": "Format must be mp3 or m4a."}), 400

    try:
        tts = gTTS(text=text, lang=lang, slow=slow)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)

        mimetype = "audio/mpeg" if fmt == "mp3" else "audio/mp4"
        filename = f"output.{fmt}"
        return send_file(buf, mimetype=mimetype, as_attachment=True, download_name=filename)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception:  # pylint: disable=broad-except
        return jsonify({"error": "Audio generation failed. Please try again."}), 500


@app.route("/languages")
def languages():
    """Return the list of supported languages as JSON."""
    return jsonify(SUPPORTED_LANGUAGES)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=port)
