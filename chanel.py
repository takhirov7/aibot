from aiogram.types import Message
from aiogram import Bot
from my_functions import get_lang
import json


CHANNEL_USERNAME = "@takhirowv"  # majburiy kanal


async def check_subscription(message: Message, bot: Bot) -> bool:
    """Foydalanuvchi kanalga obuna bo‘lganini tekshiradi"""
    user_id = message.from_user.id
    lang = get_lang(user_id)
    try:
        member = await bot.get_chat_member(CHANNEL_USERNAME, message.from_user.id)

        if member.status in ["left", "kicked"]:
            if lang == "uz":
                text = (
                    f"Siz kanalga obuna bo‘lishingiz kerak: {CHANNEL_USERNAME}\n"
                    "Obuna bo‘lgach, /love ni bosing."
                )
            elif lang == "ru":
                text = (
                    f"Вам нужно подписаться на канал: {CHANNEL_USERNAME}\n"
                    "После подписки нажмите /love."
                )
            else:
                text = (
                    f"You need to subscribe to the channel: {CHANNEL_USERNAME}\n"
                    "After subscribing, click /love."
                )
            await message.answer(text)
            return False
        return True
    except:
        await message.answer("Kanalni tekshirishda xatolik yuz berdi.")
        return False


async def love_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    lang = get_lang(user_id)
    """/love handler"""
    if not await check_subscription(message, bot):
        return  # foydalanuvchi kanalda bo‘lmasa qolgan kod ishlamaydi

    # Foydalanuvchi kanalga obuna bo‘lgan bo‘lsa

    # await message.answer("Salom! Siz kanalga obuna bo‘lgansiz ✅")
    if lang == "uz":
        text = (
            "💌 Demak, siz menga qiziqasiz, hatto obuna ham bo‘ldingiz, mening qizimni bilish uchun.\n\n"
            "❌ To‘g‘risi, qizim yo‘q, chunki hali uylanmaganman, lekin men yaxshi ko‘radigan qiz bor.\n\n"
            "🤔 Agar o‘sha qizning ismini bilmoqchi bo‘lsangiz, menga yozing: @takh1rov\n"
            "“Ismi nima o‘sha qizning?” – men sizga aytaman."
        )
    elif lang == "ru":
        text = (
            "💌 Итак, вы интересуетесь мной, даже подписались, чтобы узнать о моей девушке.\n\n"
            "❌ На самом деле девушки у меня нет, так как я ещё не женат, но есть девушка, которую я люблю.\n\n"
            "🤔 Если вы хотите узнать её имя, напишите мне: @takh1rov\n"
            "«Как зовут эту девушку?» – я вам скажу."
        )

    else:
        text = (
            "💌 So, you are interested in me, even subscribed to know about my girl.\n\n"
            "❌ Actually, I don’t have a girlfriend yet, because I’m not married, but there is a girl I like.\n\n"
            "🤔 If you want to know her name, write to me: @takh1rov\n"
            "“What is the name of that girl?” – I will tell you."
        )

    await message.answer(text, parse_mode="HTML")
