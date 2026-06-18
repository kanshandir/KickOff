from database.supabase_client import supabase


def is_registered(game_id, user_id):
    res = (
        supabase.table("game_players")
        .select("*")
        .eq("game_id", game_id)
        .eq("user_id", user_id)
        .execute()
    )
    return len(res.data) > 0


def register_player(game_id, user_id):
    return (
        supabase.table("game_players")
        .insert({
            "game_id": game_id,
            "user_id": user_id
        })
        .execute()
    )


def unregister_player(game_id, user_id):
    return (
        supabase.table("game_players")
        .delete()
        .eq("game_id", game_id)
        .eq("user_id", user_id)
        .execute()
    )