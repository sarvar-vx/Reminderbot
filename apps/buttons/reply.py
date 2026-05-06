from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_menu() -> ReplyKeyboardMarkup:
    buttons = [
        [KeyboardButton(text="➕ Eslatma qo'shish"), KeyboardButton(text="📋 Eslatmalarim")],
        [KeyboardButton(text="ℹ️ Bot haqida")]
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)