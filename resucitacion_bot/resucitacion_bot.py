import telebot
from telebot import types
from dotenv import load_dotenv
import os
import time

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

# ===============================
#  🧠 СИСТЕМНАЯ ИНИЦИАЛИЗАЦИЯ
# ===============================
print("🔌 Инициализация системы...")
time.sleep(1)
print("🧩 Загрузка модулей: RAG / AI / Fullstack")
time.sleep(1)
print("☁️ Синхронизация с облаком...")
time.sleep(1)
print("✅ Система готова к работе. Запуск Resucitación_bot...\n")

# ===============================
#  📲 МЕНЮ
# ===============================
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    buttons = [
        "🫀 Реанимация (СЛР)",
        "⚡ Шок",
        "🚑 Травма",
        "🔥 Ожоги",
        "💊 Отравления",
        "👶 Дети / новорождённые",
        "📘 Скачать алгоритмы СМП",
        "📞 Контакты"
    ]
    for b in buttons:
        markup.add(b)
    return markup


# ===============================
#  🚀 СТАРТ
# ===============================
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🚨 *Resucitación_bot v2.0* запущен!\n\n"
        "💾 Система: *AI Emergency Module*\n"
        "🧠 Модули: RAG / Fullstack / ML / Cloud Sync\n"
        "✅ Статус: *Готов к работе*\n\n"
        "Выбери раздел 👇",
        parse_mode='Markdown',
        reply_markup=main_menu()
    )


# ===============================
#  ⚙️ ОБРАБОТКА СООБЩЕНИЙ
# ===============================
@bot.message_handler(func=lambda msg: True)
def handle_message(message):
    text = message.text

    if text == "🫀 Реанимация (СЛР)":
        bot.send_message(message.chat.id,
            "🫀 *Алгоритм СЛР:*\n"
            "1️⃣ Проверить сознание и дыхание.\n"
            "2️⃣ Вызвать помощь / скорую.\n"
            "3️⃣ Начать компрессии 30:2.\n"
            "4️⃣ Использовать АВД, если доступен.\n"
            "5️⃣ Продолжать до прибытия помощи.",
            parse_mode='Markdown')

    elif text == "⚡ Шок":
        bot.send_message(message.chat.id,
            "⚡ *Алгоритм при шоке:*\n"
            "1️⃣ Оценить сознание, дыхание, пульс.\n"
            "2️⃣ Обеспечить венозный доступ, подача О₂.\n"
            "3️⃣ Инфузионная терапия.\n"
            "4️⃣ Контроль АД и пульса.\n"
            "5️⃣ Госпитализация.",
            parse_mode='Markdown')

    elif text == "🔥 Ожоги":
        bot.send_message(message.chat.id,
            "🔥 *Алгоритм при ожогах:*\n"
            "1️⃣ Прекратить воздействие фактора.\n"
            "2️⃣ Охладить участок 10-15 мин.\n"
            "3️⃣ Асептическая повязка, анальгетики.\n"
            "4️⃣ При >10% поверхности — инфузии и госпитализация.",
            parse_mode='Markdown')

    elif text == "📘 Скачать алгоритмы СМП":
        bot.send_message(message.chat.id,
            "📗 Методическое пособие: *«Алгоритмы оказания скорой медицинской помощи вне медорганизации»*\n\n"
            "⬇️ Скачать можно по ссылке:\n"
            "[📘 Скачать PDF](https://github.com/rolloerro/panichelper_kotlin-_bot-/raw/main/Algoritms_2018.pdf)",
            parse_mode='Markdown')

    elif text == "📞 Контакты":
        bot.send_message(message.chat.id,
            "👨‍⚕️ *Контакты проекта:*\n"
            "📍 Telegram: @MSL72Rph\n"
            "🤖 Разработка: TARS Systems AI Lab\n"
            "🚑 Поддержка: Фельдшеры СМП России",
            parse_mode='Markdown')

    else:
        bot.send_message(message.chat.id,
                         "Выбери раздел из меню 👇",
                         reply_markup=main_menu())


# ===============================
#  🧠 ЗАПУСК
# ===============================
print("✅ Resucitación_bot v2.0 активен и готов к работе!")
bot.polling(none_stop=True)
