from sqlalchemy import select, delete
from database.engine import async_session
from database.models import User, Reminder


async def add_user(user_id: int, username: str, full_name: str) -> None:
    async with async_session() as session:
        user = await session.get(User, user_id)
        if not user:
            session.add(User(
                id=user_id,
                username=username,
                full_name=full_name,
            ))
            await session.commit()


async def add_reminder(user_id: int, reminder_text: str, reminder_time: str) -> None:
    async with async_session() as session:
        session.add(Reminder(
            user_id=user_id,
            reminder_text=reminder_text,
            reminder_time=reminder_time,
        ))
        await session.commit()


async def get_reminders(user_id: int) -> list[Reminder]:
    async with async_session() as session:
        result = await session.execute(
            select(Reminder).where(Reminder.user_id == user_id)
        )
        return result.scalars().all()


async def delete_reminder(reminder_id: int) -> None:
    async with async_session() as session:
        await session.execute(
            delete(Reminder).where(Reminder.id == reminder_id)
        )
        await session.commit()