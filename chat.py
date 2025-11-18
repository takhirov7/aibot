import os
import asyncio
import requests
import json
from dotenv import load_dotenv
import google.generativeai as ai

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message , FSInputFile
from aiogram.filters import Command
from aiogram.enums import ChatAction
from datetime import datetime

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
API_KEY = os.getenv("GEMINI_API_KEY")
BASE_URL = os.getenv("GENERATE_IMAGE")
ENDPOINT = os.getenv("IMAGE_ENDPOINT")

API_URL = BASE_URL + ENDPOINT
ai.configure(api_key=API_KEY)
model = ai.GenerativeModel('gemini-2.5-flash')
def generate_content(full_prompt: str) -> str:
    try:
        response = model.generate_content(full_prompt)
        return response.text if hasattr(response, 'text') else "Sorry, I couldn't generate an response."
    except Exception as e:
        return f"There was an error generating the response: {str(e)}"

LIMIT = 10
LIMIT_FILE = "image_limits.json"

def load_limits():
    try:
        with open(LIMIT_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_limits(data):
    with open(LIMIT_FILE, "w") as f:
        json.dump(data, f, indent=4)

def can_generate(user_id):
    data = load_limits()
    today = datetime.now().strftime("%Y-%m-%d")

    if str(user_id) not in data:
        data[str(user_id)] = {"date": today, "count": 0}
        save_limits(data)
        return True, 0

    user_data = data[str(user_id)]

    # Sana o'zgargan — reset
    if user_data["date"] != today:
        user_data["date"] = today
        user_data["count"] = 0
        save_limits(data)
        return True, 0

    # Limitga yetgan
    if user_data["count"] >= LIMIT:
        return False, user_data["count"]

    return True, user_data["count"]

def add_generation(user_id):
    data = load_limits()
    today = datetime.now().strftime("%Y-%m-%d")

    if str(user_id) not in data:
        data[str(user_id)] = {"date": today, "count": 0}

    data[str(user_id)]["count"] += 1
    save_limits(data)

def generate_content(full_prompt: str) -> str:
    try:
        response = model.generate_content(full_prompt)
        return response.text if hasattr(response, 'text') else "Sorry, I couldn't generate an response."
    except Exception as e:
        return f"There was an error generating the response: {str(e)}"



async def start(message: Message):
    user = message.from_user.first_name
    await message.answer(f"Hello {user}! I'm Abdulloh. How can I help you today?")


async def generate_image_handler(message: Message, bot: Bot) -> None:
    user_id = message.from_user.id

    # -------- LIMIT TEKSHIRISH --------
    allowed, used = can_generate(user_id)

    if not allowed:
        await message.answer(
            f"❌ Your daily limit has been reached!\n"
            f"📌 You can generate only {LIMIT} images per day.\n"
            f"🔄 The limit will reset tomorrow."
        )
        return
    # ----------------------------------

    command_text = message.text.split(maxsplit=1)
    

        
    PROMPT = command_text[1].strip()
    
    if not PROMPT:
        await message.answer("Iltimos rasm uchun matn (prompt) kiriting.")
        return

    await bot.send_chat_action(
        chat_id=message.chat.id, 
        action=ChatAction.UPLOAD_PHOTO
    )
    
    waiting_message = await message.answer(
        "⏳ **Generating...**",
        parse_mode='Markdown'
    )

    payload = {"prompt": PROMPT}
    headers = {"Content-Type": "application/json"}
    temp_filename = f"temp_image_{message.chat.id}.png"
    
    try:
        response = requests.post(
            API_URL, 
            headers=headers, 
            data=json.dumps(payload),
            stream=True
        )

        if response.status_code == 200:

            with open(temp_filename, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)

            # 🔥 LIMITNI OSHIRAMIZ
            add_generation(user_id)

            photo_file = FSInputFile(temp_filename)
            await bot.send_photo(
                chat_id=message.chat.id, 
                photo=photo_file, 
                caption=f"Prompt: {PROMPT}"
            )
            
            await waiting_message.delete()
            os.remove(temp_filename)
            
        else:
            await bot.edit_message_text(
                chat_id=message.chat.id, 
                message_id=waiting_message.message_id, 
                text=f"❌ Xato! Status: {response.status_code}"
            )
            if os.path.exists(temp_filename): 
                os.remove(temp_filename)

    except Exception as e:
        await bot.edit_message_text(
            chat_id=message.chat.id, 
            message_id=waiting_message.message_id, 
            text=f"❌ Kutilmagan xato: {type(e).__name__}"
        )
        if os.path.exists(temp_filename): 
            os.remove(temp_filename)
        print(f"Xato: {e}")


async def handle_non_text(message: Message):
    await message.answer("Error 404 🚫")


async def chat(message: Message):
    user_message = message.text

    # ⏳ kutish xabari
    waiting_msg = await message.answer("⏳")

    response_text = generate_content(user_message)

    # kutish xabarini o'chiramiz
    await waiting_msg.delete()

    # gemini javobini yuboramiz
    await message.answer(response_text)

