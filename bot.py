#!/usr/bin/env python3
"""HasiHarf Meme Collector.

Receives reels, screenshots and links on Telegram, extracts the
on-screen text with OCR, and appends it to a Google Sheet.
"""
import os, re, tempfile, datetime
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, filters, ContextTypes

load_dotenv()
TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
SHEET_ID = os.getenv("GOOGLE_SHEET_ID", "")
CREDS = os.getenv("GOOGLE_CREDENTIALS_JSON", "")

def save_row(text, source):
    row = [datetime.datetime.now().isoformat(timespec="seconds"), text.strip(), source]
    if SHEET_ID and CREDS:
        import gspread
        gc = gspread.service_account(filename=CREDS)
        ws = gc.open_by_key(SHEET_ID).sheet1
        if ws.row_count == 0 or not ws.get_all_values():
            ws.append_row(["date", "text", "source"])
        ws.append_row(row)
    else:
        import csv
        with open("collected.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(row)

def ocr_image(path):
    import pytesseract
    from PIL import Image
    return pytesseract.image_to_string(Image.open(path), lang="ben+eng").strip()

def ocr_video(path):
    import cv2
    cap = cv2.VideoCapture(path)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1
    texts = []
    for frac in (0.2, 0.5, 0.8):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * frac))
        ok, frame = cap.read()
        if not ok:
            continue
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as t:
            cv2.imwrite(t.name, frame)
            txt = ocr_image(t.name)
            if txt and txt not in texts:
                texts.append(txt)
    cap.release()
    return "\n".join(texts)

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Send a screenshot or video of a reel and I will collect its text into the sheet. "
        "Links are saved with their caption.")

async def handle(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    caption = msg.caption or ""
    try:
        if msg.photo:
            f = await msg.photo[-1].get_file()
            with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as t:
                await f.download_to_drive(t.name)
                text = ocr_image(t.name)
            source = "photo"
        elif msg.video or msg.document:
            media = msg.video or msg.document
            f = await media.get_file()
            with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as t:
                await f.download_to_drive(t.name)
                text = ocr_video(t.name)
            source = "video"
        elif msg.text:
            urls = re.findall(r"https?://\S+", msg.text)
            text = msg.text
            source = urls[0] if urls else "text"
        else:
            await msg.reply_text("Please send a screenshot, video or link.")
            return
        full = (text + ("\n" + caption if caption else "")).strip()
        if not full:
            await msg.reply_text("I could not read any text. Try a clearer screenshot.")
            return
        save_row(full, source)
        await msg.reply_text(f"Saved to the sheet ✅\n\n{full[:500]}")
    except Exception as e:
        await msg.reply_text(f"Something went wrong: {e}")

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle))
    app.run_polling()
