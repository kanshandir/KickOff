from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from states.registration import RegistrationState
from database.supabase_client import supabase
from keyboards.main_menu import main_menu

router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext):

    user = (
        supabase.table("users")
        .select("*")
        .eq("telegram_id", message.from_user.id)
        .execute()
    )

    if user.data:
        await message.answer("Вы уже зарегистрированы", reply_markup=main_menu)
        return

    await message.answer("Введите ваше имя:")
    await state.set_state(RegistrationState.waiting_name)


@router.message(RegistrationState.waiting_name)
async def register(message: Message, state: FSMContext):

    user_insert = (
        supabase.table("users")
        .insert({
            "telegram_id": message.from_user.id,
            "username": message.from_user.username,
            "first_name": message.text
        })
        .execute()
    )

    user_id = user_insert.data[0]["id"]

    supabase.table("player_stats").insert({
        "user_id": user_id
    }).execute()

    await message.answer(
        f"Добро пожаловать, {message.text} ⚽",
        reply_markup=main_menu
    )

    await state.clear()