from aiogram import Bot, Dispatcher, html
from aiogram.types import Message
from aiogram.types import Message, CallbackQuery
from keybords import start_keyboard, reply_key
from aiogram.enums import ParseMode
import json
from aiogram import types
from aiogram.types import InputFile, InputMediaPhoto, FSInputFile

FILE_PATH = "malumot.json"


def save_lang(user_id: int, lang: str):
    """Foydalanuvchining tilini JSON faylga saqlash"""
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except:
            data = {}

    data[str(user_id)] = lang

    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def get_lang(user_id: int):
    """JSON fayldan foydalanuvchi tilini olish"""
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data.get(str(user_id))


async def language_callback(call: CallbackQuery, bot: Bot , ):
    user_id = call.from_user.id
    user=call.from_user.first_name
    lang = call.data

    save_lang(user_id, lang)  # JSON ga saqlash

    if lang == "uz":
       
     
        await call.message.answer(f"Salom {user}! Men Abdulloh. Sizga qandey yordam bera olaman ?")
        
    elif lang == "ru":
        
        await call.message.answer(f"Привет {user}! Я Abdulloh. Как я могу вам помочь? ")

    elif lang == "en":
       
        await call.message.answer(f"Hello {user}! I'm Abdulloh. How can I help you today?")
    

    await call.answer()
    await call.message.delete()


async def startup_answer(bot: Bot):
    await bot.send_message(5877969540, "Bot ishga tushdi ✅")


async def shutdown_answer(bot: Bot):
    await bot.send_message(5877969540, "Bot ishdan tohtadi ❗️")


async def tkh(message: Message, bot: Bot):

    await message.answer(
        "*Assalomu aleykum ✨*\nTilni tanlang 🇺🇿\nВыберите язык 🇷🇺\nChoose a language 🇬🇧",
        parse_mode="MarkdownV2",
        reply_markup=start_keyboard,
    )

    matn = (
        f"{message.from_user.mention_html("INFO")}\n"
        f"Ism-familiya:{message.from_user.full_name}\n"
        f"Id:{message.from_user.id}\n"
    )
    if message.from_user.username:
        matn += f"User:@{message.from_user.username}"
    await bot.send_message(5877969540, matn)


async def help_uchun(message: Message, bot: Bot):
    user_id = message.from_user.id
    lang = get_lang(user_id)

    if lang == "uz":
        text = (
            "*HELP*\n\n\n"
            "/setting till ni ozgartirish\n\n"
            "/go men haqimada malumot\n\n"
            "/links meni barcha linklarim\n\n"
            "/videos videolar\n\n"
            "/archive archive rasimlarim\n\n"
            "/love Sevgan qizim 🫣"
        )
    elif lang == "ru":
        text = (
            "*HELP*\n\n\n"
            "/setting изменить язык\n\n"
            "/go информация обо мне\n\n"
            "/links все мои ссылки\n\n"
            "/videos видео\n\n"
            "/archive архив фотографий\n\n"
            "/love девочка, которую я люблю 🫣"
        )
    else:  # default "en"
        text = (
            "*HELP*\n\n\n"
            "/setting change the language\n\n"
            "/go about me\n\n"
            "/links all my links\n\n"
            "/videos videos\n\n"
            "/archive photo archive\n\n"
            "/love The girl I love 🫣"
        )

    await message.answer(text, parse_mode="MarkdownV2")


async def setteng_my(message: Message, bot: Bot):
    await message.answer(
        "Tilni tanlang 🇺🇿\nВыберите язык 🇷🇺\nChoose a language 🇬🇧",
        parse_mode="MarkdownV2",
        reply_markup=start_keyboard,
    )


async def go_my(message: Message, bot: Bot):
    user_id = message.from_user.id
    lang = get_lang(user_id)
    if lang == "uz":
        text = (
            "💌 Salom! Men Abdulloh Tohirov.\n"
            "Men 2008 yil 29-avgustda, juma kuni, Andijon viloyati Baliqchi tumani Chinobod qishlog‘ida tavallud topganman. 👶\n"
            "Oilada 4 kishi yashaymiz: dadam, onam, men va ukam. Men bir dona ukam bor, uning ismi Ibrohimjon, u 2011-yilda tug‘ilgan. Biz Omanariq MFY, Zuhro Yulduz ko‘chasida istiqomat qilamiz. 🏡\n\n"
            "⚽️ Futbol:\n"
            "Men orzu qilardim futbolchi bo‘lishni. Menimcha, hamma bolalarning orzusi shunaqa. Hatto bir marta ham uydagilardan bu haqida so‘ramaganman, chunki O‘zbekistonda yashayman. 😅\n\n"
            "📚 Kitob:\n"
            "Kitob o‘qishga qiziqaman, ayniqsa badiiy kitoblar. Ilmiy kitoblar esa yoqmaydi. Kitob o‘qishni 2 yil oldin boshlaganman, bunga bir inson sabab bo‘lgan. Unga katta rahmat! 💕\n\n"
            "♟ Shahmat:\n"
            "Shahmat o‘ynash ham yoqadi, orada onlayn o‘ynab turaman. Elo reytingim 600.\n\n"
            "🏓 Ping-pong:\n"
            "Tenisga ham qiziqaman, kun sayin o‘ynab turaman.\n\n"
            "🎮 O‘yinlar:\n"
            "O‘yin o‘ynash meni eng katta muammoim. Agar berilib ketsam, hamma narsani tashlab, 24 soat o‘ynayman. Eng yoqtirgan o‘yinim Mobile Legend edi, lekin bu vaqtni behuda ketkazish deb hisoblab, barcha o‘yinlarimni ochirib tashlaganman. Agar kasalim tutib qolsa, o‘ynab qo‘yaman 😂.\n\n"
            "📖 O‘qish:\n"
            "Maktabda alo baholarga o‘qimasam ham, matematikani juda yaxshi bilaman. Olimpiadaga chiqqanman, ammo medal berishmagan 🥲. Informatikani umuman yoqtirmayman, darsiga kirmayman, lekin kelajakda dasturchi bo‘laman 😁. Dasturlash uchun informatika kerak, deb o‘ylashadi, ammo asosan logika va matematika kerak.\n\n"
            "🏞 Maqsadim:\n"
            "Mening maqsadim – katta loyiha yaratib, umrimni oxirigacha yetadigan pul topish. Pul topganimdan keyin shaharni tark etib, hech kim topolmaydigan joyda oilam bilan yashash. Bu meni asosiy maqsadim edi qolganlari esa hamma bolalar orzusidagi narsalar.\n\n"
            "❌ Nimani yoqtirmayman:\n"
            "* Osh dimlama 🥘\n"
            "* Kibrli odam, ikkiyuzlamachi va aldoqchi odam 🤥\n"
            "* Orqadan gapiradigan odamlar\n\n"
            "😁 Nimani yoqtiraman:\n"
            "* Ko‘p qizlar yoqadi. Haqiqatan ham yashi korganman. Shu qatori men ham yaxshi ko‘rar edim, lekin haligacha oziga aytmaganman. Agar kimligini bilmoqchi bo‘lsangiz /love ni bosing 🤫\n\n"
            "📝 Harakterim:\n"
            "* Kam gapiraman, odamlar bilan osongina kirishmayman\n"
            "* Agar yaqin odamim bo‘lsa, bularning aksi\n"
            "* Kam uxlayman, agar uyg‘otmasa 4 soat yetadi, aks holda 10 soat\n\n"
            "👫 Do‘stlarim:\n"
            "Mening barcha do‘stlarim musulmonlar va men uchun qadrli. Eng yaqinlari esa men bilan yuradiganlar va men taniganlar.\n\n"
            "👶 Yoshligim:\n"
            "Men yoshligimda buvamnikida katta bo‘lganman, shuning uchun buvamni juda yaxshi ko‘raman. Agar arxiv rasimlarni ko‘rmoqchi bo‘lsangiz: /archive. Men haqimda yoki kulgili videolarni ko‘rmoqchi bo‘lsangiz: /videos 🎥\n\n"
            "💻 Nimani bilaman:\n"
            "* Dasturlash: Python, JavaScript, HTML, CSS\n"
            "* Sement quyish, kraska qilish, svarka qilish 🛠\n"
            "* Hamir qilish 🍞 oddiy hamir emas, bozor uchun yoshligimda o‘rgangan edim 😁\n\n"
            "🤖 Bot haqida:\n"
            "Bu narsani yaratishimdan asosiy maqsad bot yaratishni o‘rganish edi, va men buning uddasidan chiqdim. /help tugmasini bosganingizda komandalar ro‘yhati chiqadi."
        )
    elif lang == "ru":
        text = (
            "💌 Привет! Я Абдуллох Тохиров.\n"
            "Я родился 29 августа 2008 года, в пятницу, в селе Чинобод, Балыкчинский район, Андижанская область. 👶\n"
            "В семье 4 человека: папа, мама, я и мой брат. У меня есть один брат, его зовут Ибрахимжон, он родился в 2011 году. Мы живём в Оманариқ МФЙ, на улице Зухро Юлдуз. 🏡\n\n"
            "⚽️ Футбол:\n"
            "Я мечтал стать футболистом. Думаю, это мечта всех детей. Даже ни разу не спрашивал об этом дома, потому что живу в Узбекистане. 😅\n\n"
            "📚 Книги:\n"
            "Люблю читать, особенно художественные книги. Научные книги не нравятся. Начал читать 2 года назад благодаря одному человеку. Большое спасибо ему! 💕\n\n"
            "♟ Шахматы:\n"
            "Люблю играть в шахматы, иногда играю онлайн. Мой рейтинг Эло 600.\n\n"
            "🏓 Пинг-понг:\n"
            "Также интересуюсь теннисом, играю каждый день.\n\n"
            "🎮 Игры:\n"
            "Игры – моя большая проблема. Если увлекусь, могу играть 24 часа, забыв обо всём. Любимая игра была Mobile Legend, но я удалил все игры, посчитав это потерей времени. Если заболею, могу сыграть 😂.\n\n"
            "📖 Учёба:\n"
            "В школе, хоть и не учусь на отлично, математику знаю очень хорошо. Участвовал в олимпиаде, но медаль не дали 🥲. Информатика мне совсем не нравится, на уроки не хожу, но в будущем стану программистом 😁. Для программирования нужна логика и математика, а не только информатика.\n\n"
            "🏞 Цель:\n"
            "Моя цель – создать большой проект и зарабатывать деньги всю жизнь. После этого хочу уйти из города и жить с семьёй в месте, где меня никто не найдёт. Это моя основная цель, остальные – как у всех детей.\n\n"
            "❌ Что не нравится:\n"
            "* Несвежая еда 🥘\n"
            "* Высокомерные, двуличные и лживые люди 🤥\n"
            "* Люди, которые говорят за спиной\n\n"
            "😁 Что нравится:\n"
            "* Много девушек нравятся 😁. Но пока я не сказал никому. Если хотите узнать кто, нажмите /love 🤫\n\n"
            "📝 Характер:\n"
            "* Мало говорю, тяжело завожу знакомства\n"
            "* Если есть близкий человек, это меняется\n"
            "* Сплю мало, если не будят – 4 часа, иначе 10 часов\n\n"
            "👫 Друзья:\n"
            "Все мои друзья мусульмане и дорогие мне. Ближайшие – те, кто рядом и кого я знаю.\n\n"
            "👶 Детство:\n"
            "В детстве жил у бабушки, очень её люблю. Если хотите посмотреть архивные фото: /archive. Если хотите узнать обо мне или посмотреть смешные видео: /videos 🎥\n\n"
            "💻 Что знаю:\n"
            "* Программирование: Python, JavaScript, HTML, CSS\n"
            "* Заливка цемента, покраска, сварка 🛠\n"
            "* Замешивание теста 🍞 не простое, а для рынка, чему научился в детстве 😁\n\n"
            "🤖 О боте:\n"
            "Основная цель создания этого бота была изучить создание ботов, и я справился. Нажав /help, вы увидите список команд."
        )
    else:
        text = (
            "💌 Hello! I am Abdulloh Tohirov.\n"
            "I was born on August 29, 2008, Friday, in Chinobod village, Baliqchi district, Andijan region. 👶\n"
            "There are 4 people in my family: my dad, mom, me, and my brother. I have one brother, his name is Ibrohimjon, born in 2011. We live in Omanariq MFY, Zuhro Yulduz street. 🏡\n\n"
            "⚽️ Football:\n"
            "I dreamed of becoming a football player. I think every child has the same dream. I never asked about this at home, because I live in Uzbekistan. 😅\n\n"
            "📚 Books:\n"
            "I enjoy reading, especially fiction books. I don’t like scientific books. I started reading 2 years ago thanks to one person. Big thanks to them! 💕\n\n"
            "♟ Chess:\n"
            "I like playing chess, sometimes online. My Elo rating is 600.\n\n"
            "🏓 Ping-pong:\n"
            "I am also interested in tennis and play daily.\n\n"
            "🎮 Games:\n"
            "Playing games is my biggest problem. If I get absorbed, I can play 24 hours forgetting everything. My favorite game was Mobile Legend, but I deleted all games considering it a waste of time. If I get sick, I may play 😂.\n\n"
            "📖 Studies:\n"
            "At school, even if I don’t study for excellent grades, I know math very well. I participated in olympiads but wasn’t awarded a medal 🥲. I don’t like informatics at all and don’t attend the class, but in the future, I will become a programmer 😁. Programming requires logic and math, not just informatics.\n\n"
            "🏞 Goal:\n"
            "My goal is to create a big project and earn money for life. After earning, I want to leave the city and live with my family in a place where no one can find me. This is my main goal; the rest are like all children’s dreams.\n\n"
            "❌ Dislikes:\n"
            "* Bad food 🥘\n"
            "* Arrogant, two-faced, and dishonest people 🤥\n"
            "* People who talk behind your back\n\n"
            "😁 Likes:\n"
            "* Many girls I like 😁. Honestly, I haven’t told anyone yet. If you want to know who, press /love 🤫\n\n"
            "📝 Character:\n"
            "* I talk little and don’t easily socialize\n"
            "* If I have a close person, this changes\n"
            "* I sleep little, if not woken – 4 hours, otherwise 10 hours\n\n"
            "👫 Friends:\n"
            "All my friends are Muslims and dear to me. The closest are those who stay with me and I know.\n\n"
            "👶 Childhood:\n"
            "In my childhood, I lived at my grandmother’s house, and I love her very much. If you want to see archive photos: /archive. If you want to know about me or see funny videos: /videos 🎥\n\n"
            "💻 Skills:\n"
            "* Programming: Python, JavaScript, HTML, CSS\n"
            "* Cement pouring, painting, welding 🛠\n"
            "* Dough making 🍞 not ordinary, for market, learned in childhood 😁\n\n"
            "🤖 About the bot:\n"
            "The main purpose of creating this bot was to learn bot development, and I succeeded. Press /help to see the list of commands."
        )
    await message.answer(
        text,
    )


async def links(message: Message, bot: Bot):
    await message.answer(
        "*Links*\n\n\n"
        "+998940092065 tel-nomer\n\n"
        "/@takh1rov telegram\n\n"
        "/_takhirov.1 instagram\n\n"
        "/@takh1row tiktok\n\n"
        "/abdullohtakhirov7@gmail.com Gmail\n\n",
        parse_mode="MarkdownV2",
    )


from aiogram.types import FSInputFile, InputMediaPhoto


async def archive(message: types.Message):
    # Rasmlar yo'llari
    image_paths = [
        "img/IMG1.jpg",
        "img/IMG2.jpg",
        "img/IMG3.jpg",
        "img/IMG4.jpg",
        "img/IMG5.jpg",
        "img/IMG6.jpg",
        "img/IMG7.jpg",
    ]


    # MediaGroup yaratish
    media = []
    for idx, path in enumerate(image_paths):
        media.append(
            InputMediaPhoto(
                media=FSInputFile(path),  # har bir rasm alohida FSInputFile
                caption="📸 2023-2025 archive" if idx == 0 else None,
            )
        )

    # Birgalikda yuborish
    await message.answer_media_group(media)
