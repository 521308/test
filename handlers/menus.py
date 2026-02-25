from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, Message, KeyboardButton, InlineQueryResultLocation, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from lexicon.texts import LEXICON_MENUS
from keyboards.archive import ARCHIVED_KEYBOARD_MENU0

class Menu:
    async def menu_0(self, message: Message):
        await message.answer(LEXICON_MENUS['0'], reply_markup=ARCHIVED_KEYBOARD_MENU0)

    async def sklad_menu_1(self, message: Message):
        pass

    async def analitycs_menu_1(self, message: Message):
        pass

    async def create_menu_1(self, message: Message):
        pass