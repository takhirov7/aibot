import asyncio
import os
import logging
import sys
from dotenv import load_dotenv
import google.generativeai as ai
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, BotCommand, CallbackQuery, FSInputFile
from aiogram.enums import ParseMode ,ChatAction
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import Command

from my_functions import (
    startup_answer,
    shutdown_answer,
    tkh,
    language_callback,
    help_uchun,
    setteng_my,
    go_my,
    links,
    archive,
)
from chat import chat,handle_non_text,generate_image_handler
from chanel import love_handler

# Token

load_dotenv()
BASE_URL = os.getenv("GENERATE_IMAGE")
ENDPOINT = os.getenv("IMAGE_ENDPOINT")

API_URL = BASE_URL + ENDPOINT
TOKEN = os.getenv("TELEGRAM_TOKEN")
API_KEY = os.getenv("GEMINI_API_KEY")

ai.configure(api_key=API_KEY)
model = ai.GenerativeModel('gemini-2.5-flash')

dp = Dispatcher()


async def start():
    # Bot va Dispatcher yaratamiz
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()

    # Startup va Shutdown eventlari
    dp.startup.register(startup_answer)
    dp.shutdown.register(shutdown_answer)
    # Handlerlar
    dp.message.register(generate_image_handler, Command("image"))
    dp.message.register(tkh, Command("start"))
    dp.message.register(help_uchun, Command("help"))
    dp.message.register(setteng_my, Command("setting"))
    dp.callback_query.register(language_callback)
    dp.message.register(go_my, Command("go"))
    dp.message.register(love_handler, Command("love"))
    dp.message.register(links, Command("links"))
    dp.message.register(archive, Command("archive"))

    # 2. Matnga asoslangan triggerlar
    dp.message.register(help_uchun, F.text.lower() == "help 🆘")
    dp.message.register(go_my, F.text.lower() == "go ℹ️")
    dp.message.register(setteng_my, F.text.lower() == "setting ⚙️")

    # 3. Oddiy matnlar — "/" bilan boshlanmasa CHAT ishlaydi
    dp.message.register(chat, F.text & ~F.text.startswith("/"))

    # 4. Non-text — rasm, video, fayl va h.k.
    dp.message.register(handle_non_text, ~F.text)
    # Buyruqlar
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Start ▶"),
            BotCommand(command="help", description="Help 🆘"),
            BotCommand(command="setting", description="Setting ⚙️"),
        ]
    )

    # Polling
    await dp.start_polling(bot, polling_timeout=1)


import logging
import sys
import asyncio

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("bot.log"),  # Fayl avtomatik yaratiladi
            logging.StreamHandler(sys.stdout),
        ],
    )
    asyncio.run(start())
