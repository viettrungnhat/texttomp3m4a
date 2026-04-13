# texttomp3m4a

**Chuyển văn bản đa ngôn ngữ thành tệp âm thanh MP3 / M4A**  
Multilingual text-to-speech converter – produces MP3 and M4A audio files.

---

## Tính năng / Features

- 🌍 Hỗ trợ 20+ ngôn ngữ (Vietnamese, English, French, Spanish, Japanese, Korean, Chinese, …)
- 🎵 Xuất tệp MP3 và M4A
- ⚡ Giao diện dòng lệnh (CLI) và giao diện web (Flask)
- 🐢 Tùy chọn tốc độ đọc chậm

---

## Cài đặt / Installation

```bash
pip install -r requirements.txt
```

---

## Sử dụng CLI / CLI Usage

```bash
# Tiếng Việt → MP3
python texttomp3m4a.py "Xin chào thế giới" --lang vi --output hello.mp3

# English → M4A
python texttomp3m4a.py "Hello, world!" --lang en --output hello.m4a

# Slow speech
python texttomp3m4a.py "Bonjour" --lang fr --slow --output bonjour.mp3

# List supported languages
python texttomp3m4a.py --list-languages "placeholder"
```

### CLI Options

| Option | Default | Description |
|--------|---------|-------------|
| `-l, --lang` | `vi` | Language code |
| `-o, --output` | `output.mp3` | Output file (.mp3 or .m4a) |
| `--slow` | off | Use slower speech rate |
| `--list-languages` | — | Print all supported languages |

---

## Giao diện web / Web Interface

```bash
python app.py
# Open http://localhost:5000
```

---

## Ngôn ngữ được hỗ trợ / Supported Languages

| Code | Language |
|------|----------|
| `vi` | Tiếng Việt (Vietnamese) |
| `en` | English |
| `fr` | Français (French) |
| `es` | Español (Spanish) |
| `de` | Deutsch (German) |
| `it` | Italiano (Italian) |
| `pt` | Português (Portuguese) |
| `ja` | 日本語 (Japanese) |
| `ko` | 한국어 (Korean) |
| `zh` | 中文 (Chinese Simplified) |
| `zh-TW` | 繁體中文 (Chinese Traditional) |
| `ru` | Русский (Russian) |
| `ar` | العربية (Arabic) |
| `th` | ภาษาไทย (Thai) |
| `nl` | Nederlands (Dutch) |
| `pl` | Polski (Polish) |
| `sv` | Svenska (Swedish) |
| `tr` | Türkçe (Turkish) |
| `hi` | हिन्दी (Hindi) |
| `id` | Bahasa Indonesia (Indonesian) |

---

## Kiểm thử / Tests

```bash
python -m pytest tests.py -v
```
