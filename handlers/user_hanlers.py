from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, WebAppInfo, InlineKeyboardMarkup
from sqlalchemy.sql.operators import not_match_op

from database.operations import SQL
from handlers.menus import Menu

router = Router()
menu = Menu()
sql = SQL()

@router.message(CommandStart())
async def start_menu_0(message: Message):
    await menu.menu_0(message)

@router.callback_query('sklad')
async def sklad_menu_1(call: CallbackQuery):
    nom_list = await sql.GET_MONENCLATURES_LIST()
    result = {}
    for nom in nom_list:
        result[f'nomenclature_{nom.id}'] = nom.name


@router.callback_query(F.data.startswith('nomenclature_'))
async def nomenclature_page(call: CallbackQuery):
    pass