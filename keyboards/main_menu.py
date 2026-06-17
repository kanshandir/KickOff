from aiogram.types import ReplyKeyboardMarkup
from aiogram.types import KeyboardButton


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="👤 Профиль"
            )
        ],
        [
            KeyboardButton(
                text="⚽ Ближайшие игры"
            )
        ]
    ],
    resize_keyboard=True
)