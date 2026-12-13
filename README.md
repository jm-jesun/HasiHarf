# HasiHarf Meme Collector Bot

Telegram bot: phone theke funny reel / screenshot share korlei bot on-screen text collect kore Google Sheet-e save kore dey.

## Flow
1. Facebook reel posondo hole Telegram-e bot-er kache share koro (screenshot ba video file dile best kaj kore, link dileo link + caption save hoy).
2. Bot video theke frame niye / chobi theke OCR diye text pore.
3. Text, source link, date Google Sheet-e notun row hishebe add hoy.
4. Bot reply diye janiye dey save hoyeche kina.

## Setup
1. Telegram-e @BotFather theke bot baniye token nao. Token karo sathe share korba na, chat-e pathaba na.
2. `.env.example` copy kore `.env` baniye token bosao.
3. Google Sheet-er jonno service account JSON baniye sheet-ta oi email-e share koro, path `.env`-e dao.
4. Install: `pip install -r requirements.txt`
5. OCR-er jonno system-e Tesseract lagbe (Bangla + English): `tesseract-ocr`, `tesseract-ocr-ben`.
6. Run: `python bot.py`

## Note
- Collect kora text diye nijer moto original meme banano hobe, onner meme hubuhu copy/repost na.
- Facebook link theke sob somoy video download hoy na, tai screenshot/video share korle text paowa nishchit.
