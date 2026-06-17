from aiogram import Router
from aiogram.types import Message

from database.supabase_client import supabase

router = Router()

@router.message(lambda m: m.text == "👤 Профиль")
async def profile(message: Message):

    user = (
        supabase.table("users")
        .select("*")
        .eq("telegram_id", message.from_user.id)
        .execute()
    )

    if not user.data:
        await message.answer("Вы не зарегистрированы. /start")
        return

    user = user.data[0]
    user_id = user["id"]

    stats_resp = (
        supabase.table("player_stats")
        .select("*")
        .eq("user_id", user_id)
        .execute()
    )

    # 👉 ВАЖНЫЙ FIX
    if not stats_resp.data:
        stats_resp = supabase.table("player_stats").insert({
            "user_id": user_id
        }).execute()

    s = stats_resp.data[0]

    matches = s["matches"]
    wins = s["wins"]
    draws = s["draws"]
    losses = s["losses"]

    win_rate = round((wins / matches) * 100, 1) if matches > 0 else 0

    text = f"""
👤 Профиль игрока

Имя: {user['first_name']}

📊 Статистика:

⚽️ Матчей: {matches}
🟢 Побед: {wins}
🟡 Ничьих: {draws}
🔴 Поражений: {losses}

📈 Win rate: {win_rate}%
"""

    await message.answer(text)