# HasiHarf Meme Collector

A Telegram bot that collects the on-screen text from funny reels and saves it to a Google Sheet, so meme ideas can be reviewed and turned into original content later.

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Telegram Bot API](https://img.shields.io/badge/Telegram-Bot%20API-2CA5E0)
![License](https://img.shields.io/badge/License-MIT-green)

## How it works

1. You see a funny reel on your phone.
2. You share a screenshot or the video file to the bot on Telegram (a link also works, the link and caption are saved).
3. The bot reads the on-screen text with OCR (Bangla + English). For videos it samples frames and merges the text it finds.
4. The text, source and date are appended as a new row in Google Sheets.
5. The bot replies with a confirmation and the collected text.

## Features

- Photo, video, document, link and plain-text input
- OCR for Bangla and English text (Tesseract)
- Video frame sampling for reels
- Google Sheets storage with a local CSV fallback
- No secrets in the codebase: all credentials come from environment variables

## Tech stack

- Python 3.11+
- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- Tesseract OCR via `pytesseract`, Pillow and OpenCV
- Google Sheets via `gspread`

## Getting started

### 1. Create the bot

Open [@BotFather](https://t.me/BotFather) on Telegram, send `/newbot`, and follow the steps. BotFather gives you a token. Treat the token like a password: never commit it, share it, or paste it in chat.

### 2. Configure environment variables

```bash
cp .env.example .env
```

Fill in `.env`:

| Variable | Description |
| --- | --- |
| `TELEGRAM_BOT_TOKEN` | Token from BotFather |
| `GOOGLE_SHEET_ID` | ID from your Google Sheet URL |
| `GOOGLE_CREDENTIALS_JSON` | Path to a Google service-account JSON file |

Share the Google Sheet with the service account email so the bot can write to it. If the Google variables are left empty, rows are saved to a local `collected.csv` instead.

### 3. Install and run

Tesseract must be installed on the system, including Bangla language data (`tesseract-ocr` and `tesseract-ocr-ben` on Debian/Ubuntu).

```bash
pip install -r requirements.txt
python bot.py
```

Then open your bot in Telegram, send `/start`, and share a screenshot or video to test it.

## Sheet format

| date | text | source | status |
| --- | --- | --- | --- |
| 2026-12-14T02:30:00 | collected meme text | photo / video / link | |

## Project structure

```text
.
├── bot.py            # Bot entry point and message handling
├── requirements.txt  # Python dependencies
├── .env.example      # Example environment configuration (no real secrets)
├── SECURITY.md       # How secrets are handled
└── README.md
```

## Notes

- Collected text is used as inspiration for original memes. Other creators' content is not copied or reposted.
- Facebook links do not always expose the video file, so sharing a screenshot or the video itself gives the most reliable OCR result.

## License

Released under the [MIT License](LICENSE).
