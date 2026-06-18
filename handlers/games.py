from aiogram import Router
from aiogram.types import Message
from database.games import get_active_games

router = Router()

@router.message(lambda m: m.text == "⚽ Ближайшие игры")
async def nearest_games(message: Message):
    games = get_active_games()
    if not games:
        await message.answer("📭 Сейчас нет активных игр")
        return
    for game in games:
        text = (
            f"🏟 <b>{game['field_name']}</b>\n\n"
            f"📍 {game['address']}\n"
            f"📅 {game['game_date']}\n\n"
            f"👥 {game['current_players']}/{game['max_players']}"
        )
        await message.answer(text, parse_mode="HTML")