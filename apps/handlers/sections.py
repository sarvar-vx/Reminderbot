import re
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove
from apps.buttons.inline import reminder_action_button
from apps.buttons.reply import main_menu
from apps.states.states import Form
from database.db_query import add_user
from database.db_query import get_reminders
from apps.buttons.inline import reminder_delete_button

section_router = Router()


# Start handler
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await add_user(
        user_id=message.from_user.id,
        username=message.from_user.username,
        full_name=message.from_user.full_name,
    )
    await message.answer(
        text=(
            "🌟 <b>Xush kelibsiz!</b>\n\n"
            "Bu bot sizga eslatmalar yaratish va boshqarishda yordam beradi.\n"
            "Quyidagi menyudan foydalaning 👇"
        ),
        reply_markup=main_menu(),
        parse_mode="HTML",
    )


# Add Reminder
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(F.text == "➕ Eslatma qo'shish")
async def add_reminder_handler(message: Message, state: FSMContext) -> None:
    await message.answer(
        text=(
            "📝 <b>Eslatma matni</b>\n\n"
            "Eslatma uchun xabar yozing:"
        ),
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="HTML",
    )
    await state.set_state(Form.waiting_for_reminder_text)


@section_router.message(Form.waiting_for_reminder_text)
async def get_reminder_text_handler(message: Message, state: FSMContext) -> None:
    await state.update_data(reminder_text=message.text)
    await message.answer(
        text=(
            "🕐 <b>Vaqtni kiriting</b>\n\n"
            "Eslatma qaysi vaqtda yuborilsin?\n"
            "<i>Masalan: 14:30</i>"
        ),
        parse_mode="HTML",
    )
    await state.set_state(Form.waiting_for_reminder_time)


@section_router.message(Form.waiting_for_reminder_time)
async def get_reminder_time_handler(message: Message, state: FSMContext) -> None:
    time_pattern = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")

    if not time_pattern.match(message.text):
        await message.answer(
            text=(
                "⚠️ <b>Noto'g'ri format!</b>\n\n"
                "Vaqtni quyidagi formatda kiriting:\n"
                "<i>Masalan: 14:30</i>"
            ),
            parse_mode="HTML",
        )
        return

    await state.update_data(reminder_time=message.text)
    await message.answer(
        text=(
            "✅ <b>Eslatma tayyor!</b>\n\n"
            "Saqlashni tasdiqlaysizmi?"
        ),
        reply_markup=reminder_action_button(),
        parse_mode="HTML",
    )


# Show Reminders
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(F.text == "📋 Eslatmalarim")
async def show_reminders_handler(message: Message) -> None:
    reminders = await get_reminders(user_id=message.from_user.id)

    if not reminders:
        await message.answer(
            text=(
                "📋 <b>Eslatmalaringiz</b>\n\n"
                "Hali eslatmalar yo'q.\n"
                "<i>Yangi eslatma qo'shish uchun '➕ Eslatma qo'shish' tugmasini bosing.</i>"
            ),
            parse_mode="HTML",
        )
        return

    for i, reminder in enumerate(reminders, start=1):
        await message.answer(
            text=(
                f"<b>{i}. eslatma</b>\n\n"
                f"📝 <b>Matn:</b> {reminder.reminder_text}\n"
                f"🕐 <b>Vaqt:</b> {reminder.reminder_time}"
            ),
            reply_markup=reminder_delete_button(reminder.id),
            parse_mode="HTML",
        )

# About Bot
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(F.text == "ℹ️ Bot haqida")
async def about_bot_handler(message: Message) -> None:
    await message.answer(
        text=(
            "🤖 <b>Bot haqida</b>\n\n"
            "📌 <b>Nomi:</b> Eslatma boti\n"
            "👨‍💻 <b>Dasturchi:</b> Sarvar\n"
            "🛠 <b>Texnologiyalar:</b> Python, Aiogram, PostgreSQL\n\n"
            "📋 <b>Imkoniyatlari:</b>\n"
            "• Eslatma yaratish\n"
            "• Eslatmalarni ko'rish\n"
            "• Eslatmalarni o'chirish\n\n"
            "📬 <b>Murojaat uchun:</b> @sarvar_vx\n\n"
            "⚡️ <i>Powered by CLX Studio</i>"
        ),
        parse_mode="HTML",
    )