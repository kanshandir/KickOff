from database.supabase_client import supabase


def get_active_games():
    res = (
        supabase.table("games")
        .select("*")
        .eq("status", "active")
        .order("game_date", desc=False)
        .execute()
    )

    return res.data