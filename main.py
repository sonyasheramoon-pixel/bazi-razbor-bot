import os, re
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.enums.parse_mode import ParseMode

from texts_cat import MENU, HELP, REACTIONS, pick, detect_mode
from bazi_calc import calc_bazi
from format_cat import format_full

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "TEST")
WEBHOOK_BASE = os.getenv("WEBHOOK_BASE", "")
WEBHOOK_PATH = f"/webhook/{BOT_TOKEN}"

bot = Bot(BOT_TOKEN, parse_mode=ParseMode.MARKDOWN)
dp = Dispatcher()
app = FastAPI()

DATE_RE = re.compile(r"(\\d{2})\\.(\\d{2})\\.(\\d{4})\\s+(\\?\\?:\\?\\?|\\d{2}:\\d{2})")

@dp.message(F.text == "/start")
async def start(msg: Message):
    await msg.answer(MENU)

@dp.message(F.text)
async def handle(msg: Message):
    m = DATE_RE.search(msg.text or "")
    if not m:
        await msg.answer(HELP)
        return

    d, mth, y, time = m.groups()
    hour = None if "?" in time else int(time.split(":")[0])
    bazi = calc_bazi(int(y), int(mth), int(d), hour)
    await msg.answer(format_full(bazi))

@app.post(WEBHOOK_PATH)
async def webhook(req: Request):
    await dp.feed_raw_update(bot, await req.json())
    return {"ok": True}
