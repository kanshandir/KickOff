from database.supabase_client import supabase


def get_active_games():
    res = (
        supabase.table("games")
        .select("*")
        .eq("status", "active")
        .order("game_date")
        .execute()
    )
    return res.data


def get_game(game_id):
    res = (
        supabase.table("games")
        .select("*")
        .eq("id", game_id)
        .single()
        .execute()
    )
    return res.data


def update_players_count(game_id, value):
    supabase.table("games") \
        .update({"current_players": value}) \
        .eq("id", game_id) \
        .execute()