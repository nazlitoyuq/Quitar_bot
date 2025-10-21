import os
import json
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# ==== Токен твоего бота ====
TOKEN = "8263237354:AAEWIBZoSV3Wd5DhkSDDatoRS4ZklKUUg5M"
PROGRESS_FILE = "progress.json"

# ==== Список уроков (все через ссылки) ====
lessons = [
    {"title": "🎸 Урок 1: Основы гитары", "url": "https://ru.files.fm/u/7b2wdd89mc"},
    {"title": "🎵 Урок 2: Какие виды гитар бывают", "url": "https://ru.files.fm/u/36apswk728"},
    {"title": "🎶 Урок 3: Как держать гитару", "url": "https://ru.files.fm/u/fgrejnfq28"},
    {"title": "🖐️ Урок 4: Как играть бои и аккорды", "url": "https://ru.files.fm/u/f9sy9dsqvf"},
    {"title": "🎼 Урок 5: Аккорды G B7", "url": "https://ru.files.fm/u/njh2d5zq8d"},
    {"title": "🎤 Урок 6: Баррэ и аккорды F F# Fm", "url": "https://ru.files.fm/u/7hgvdnq8cj"},
    {"title": "🧠 Урок 7: Баррэ с верхней посадкой", "url": "https://ru.files.fm/u/ya3eqtd45k"},
    {"title": "🎧 Урок 8: Баррэ с нижней посадкой (1)", "url": "https://ru.files.fm/u/7v8xxy7pjq"},
    {"title": "🔥 Урок 9: Баррэ с нижней посадкой (2)", "url": "https://ru.files.fm/u/sma8bp4v8a"},
    {"title": "🏁 Урок 10: Первая песня", "url": "https://ru.files.fm/u/rg94k5mgc2"},
]

# ==== Загрузка прогресса ====
def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_progress(progress):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f)

# ==== /start ====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    progress = load_progress()
    user_progress = progress.get(user_id, [])

    keyboard = []
    for i, lesson in enumerate(lessons):
        title = lesson["title"]
        if i in user_progress:
            title = "✅ " + title
        keyboard.append([InlineKeyboardButton(title, callback_data=str(i))])

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎸 Привет! Добро пожаловать в школу гитары!\n\nВыбери урок 👇",
        reply_markup=reply_markup
    )

# ==== Обработка выбора урока ====
async def lesson_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    index = int(query.data)
    lesson = lessons[index]

    user_id = str(query.from_user.id)
    progress = load_progress()
    user_progress = progress.get(user_id, [])

    if index not in user_progress:
        user_progress.append(index)
        progress[user_id] = user_progress
        save_progress(progress)

    await query.edit_message_text(
        f"🎥 {lesson['title']}\n\n👉 Смотри урок по ссылке:\n{lesson['url']}"
    )

# ==== Запуск бота ====
if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(lesson_handler))

    print("✅ Бот запущен! Напиши /start в Telegram.")

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(app.run_polling())
