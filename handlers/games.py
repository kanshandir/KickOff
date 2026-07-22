from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from database.games import get_active_games, get_game, update_players_count
from database.game_players import is_registered, register_player, unregister_player

router = Router()


# -------------------------
# БЛИЖАЙШИЕ ИГРЫ
# -------------------------

@router.message(lambda m: "Ближайшие игры" in (m.text or ""))
async def nearest_games(message: Message):

    games = get_active_games()

    if not games:
        await message.answer("📭 Нет активных игр")
        return

    for game in games:

        game_id = game["id"]
        user_id = message.from_user.id  # ✅ int, НЕ uuid и НЕ str

        registered = is_registered(game_id, user_id)

        if registered:
            keyboard = InlineKeyboardMarkup(
                inline_keyboard=[
                    [
                        InlineKeyboardButton(
                            text="❌ Отменить запись",
                            callback_data=f"unreg_{game_id}"
                        )
                    ]
                ]
            )
        else:
            keyboard = InlineKeyboardMarkup(
                inline_keyboard=[
                    [
                        InlineKeyboardButton(
                            text="✅ Записаться",
                            callback_data=f"reg_{game_id}"
                        )
                    ]
                ]
            )

        text = (
            f"🏟 {game['field_name']}\n\n"
            f"📍 {game['address']}\n"
            f"📅 {game['game_date']}\n\n"
            f"👥 {game['current_players']}/{game['max_players']}"
        )

        await message.answer(text, reply_markup=keyboard)


# -------------------------
# ЗАПИСАТЬСЯ
# -------------------------

@router.callback_query(F.data.startswith("reg_"))
async def register(callback: CallbackQuery):

    game_id = callback.data.split("_")[1]
    user_id = callback.from_user.id  # ✅ int

    if is_registered(game_id, user_id):
        await callback.answer("Вы уже записаны")
        return

    register_player(game_id, user_id)

    game = get_game(game_id)

    update_players_count(game_id, game["current_players"] + 1)

    await callback.answer("Вы записались")

    await callback.message.edit_reply_markup(
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="❌ Отменить запись",
                        callback_data=f"unreg_{game_id}"
                    )
                ]
            ]
        )
    )


# -------------------------
# ОТМЕНИТЬ ЗАПИСЬ
# -------------------------

@router.callback_query(F.data.startswith("unreg_"))
async def unregister(callback: CallbackQuery):

    game_id = callback.data.split("_")[1]
    user_id = callback.from_user.id  # ✅ int

    if not is_registered(game_id, user_id):
        await callback.answer("Вы не записаны")
        return

    unregister_player(game_id, user_id)

    game = get_game(game_id)

    new_value = max(game["current_players"] - 1, 0)

    update_players_count(game_id, new_value)

    await callback.answer("Запись отменена")

    await callback.message.edit_reply_markup(
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="✅ Записаться",
                        callback_data=f"reg_{game_id}"
                    )
                ]
            ]
        )
    )