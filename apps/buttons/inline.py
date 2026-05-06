from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


# Reminder action
# ----------------------------------------------------------------------------------------------------------------------
def reminder_action_button():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Saqlash", callback_data="save"),
            InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel"),
        ]
    ])


# Reminder delete
# ----------------------------------------------------------------------------------------------------------------------
def reminder_delete_button(reminder_id: int):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🗑 O'chirish", callback_data=f"delete_{reminder_id}"),
        ]
    ])