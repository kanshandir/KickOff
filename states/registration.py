from aiogram.fsm.state import State, StatesGroup


class RegistrationState(StatesGroup):
    waiting_photo = State()
    waiting_name = State()