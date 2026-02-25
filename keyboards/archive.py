from aiogram.types import InlineKeyboardMarkup
from keyboards.builder import create_inline_kb
from lexicon.buttons import BUTTONS_MENU0

ARCHIVED_KEYBOARD_MENU0: InlineKeyboardMarkup = create_inline_kb(1, **BUTTONS_MENU0)
