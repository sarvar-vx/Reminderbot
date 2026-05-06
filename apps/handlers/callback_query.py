from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from apps.buttons.reply import main_menu
from database.db_query import add_reminder
from database.db_query import delete_reminder

callback_router = Router()


# Cancel handler
# ----------------------------------------------------------------------------------------------------------------------
@callback_router.callback_query(F.data == "cancel")
async def cancel_handler(callback: CallbackQuery):
    await callback.message.delete()
    await callback.message.answer("❌ Eslatma bekor qilindi!", reply_markup=main_menu())
    await callback.answer()


# Save handler
# ----------------------------------------------------------------------------------------------------------------------
@callback_router.callback_query(F.data == "save")
async def save_handler(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()

    reminder_text = data.get("reminder_text")
    reminder_time = data.get("reminder_time")

    await add_reminder(
        user_id=callback.from_user.id,
        reminder_text=reminder_text,
        reminder_time=reminder_time,
    )

    await callback.message.delete()
    await callback.message.answer(
        text=(
            "✅ <b>Eslatma saqlandi!</b>\n\n"
            f"📝 <b>Matn:</b> {reminder_text}\n"
            f"🕐 <b>Vaqt:</b> {reminder_time}"
        ),
        reply_markup=main_menu(),
        parse_mode="HTML",
    )
    await state.clear()
    await callback.answer()


# Delete handler
# ----------------------------------------------------------------------------------------------------------------------
@callback_router.callback_query(F.data.startswith("delete_"))
async def delete_reminder_handler(callback: CallbackQuery):
    reminder_id = int(callback.data.split("_")[1])

    await delete_reminder(reminder_id=reminder_id)

    await callback.message.delete()
    await callback.answer("🗑 Eslatma o'chirildi!")