import telebot
from config import token
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup
timetable = {
    "Понедельник": "Алгебра, Физика, Русский язык, Литература, История, ОБЖ",
    "Вторник": "Геометрия, Химия, Английский язык, Обществознание, Физкультура, Информатика",
    "Среда": "Русский язык, Алгебра, Биология, География, Физика, Английский язык",
    "Четверг": "Литература, Геометрия, Химия, Физкультура, История, Обществознание",
    "Пятница": "Алгебра, Русский язык, Английский язык, Биология, Информатика, Физика",    
}

bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def send_message(message):
    keyboard = InlineKeyboardMarkup()
    keyboard.add([
        InlineKeyboardButton('Понедельник', callback_data = bot.send_message(message.chat.id, (f"Понедельник,Алгебра, Физика, Русский язык, Литература, История, ОБЖ"))),
        InlineKeyboardButton('Вторник', callback_data = bot.send_message(message.chat.id, (f"Вторник,Геометрия, Химия, Английский язык, Обществознание, Физкультура, Информатика"))),
        InlineKeyboardButton('Среда', callback_data = bot.send_message(message.chat.id, (f"Среда,Русский язык, Алгебра, Биология, География, Физика, Английский язык"))),
        InlineKeyboardButton('Четверг', callback_data = bot.send_message(message.chat.id, (f"Четверг,Литература, Геометрия, Химия, Физкультура, История, Обществознание"))),
        InlineKeyboardButton('Пятница', callback_data = bot.send_message(message.chat.id, (f"Пятница,Алгебра, Русский язык, Английский язык, Биология, Информатика, Физика")))
        
        ])
    bot.send_message(message.chat.id, 'Привет, это бот для онлайн школ! Здесь ты можешь посмотреть расписание!', keyboard=keyboard)

bot.infinity_polling()
