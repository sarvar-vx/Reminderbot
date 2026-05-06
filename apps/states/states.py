from aiogram.fsm.state import State, StatesGroup


class Form(StatesGroup):
    waiting_for_reminder_text = State()
    waiting_for_reminder_time = State()