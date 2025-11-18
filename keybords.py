from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


reply_key = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="help 🆘",
            ),
            KeyboardButton(
                text="setting ⚙️",
            ),
        ],
        [
            KeyboardButton(
                text="go ℹ️",
            ),
        ],
    ],
    resize_keyboard=True,  # klaviatura ekranga moslashadi
    one_time_keyboard=True,
    input_field_placeholder="Choose a button 👇",
)


start_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 uz", callback_data="uz"),
            InlineKeyboardButton(text="🇷🇺 ru", callback_data="ru"),
        ],
        [
            InlineKeyboardButton(text="🇬🇧 en", callback_data="en"),
        ],
    ]
)
