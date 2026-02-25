from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, Message, KeyboardButton, InlineQueryResultLocation, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder

def create_inline_kb(width: int | list[int], links: dict[str, str] | None = None, addit_lex: dict[str, str] | None = None,  **kwargs: str) -> InlineKeyboardMarkup:
    kb_builder: InlineKeyboardBuilder = InlineKeyboardBuilder()
    buttons: list[InlineKeyboardButton] = []

    if links:
        for link, name in links.items():
            buttons.append(InlineKeyboardButton(text=name, url=link))
    if kwargs:
        for button, text in kwargs.items():
             buttons.append(InlineKeyboardButton(text=text, url=button)) if button.startswith("https://") else buttons.append(InlineKeyboardButton(text=str(text), callback_data=button))

    kb_builder.add(*buttons)
    if isinstance(width, int):
        kb_builder.adjust(width)
    else:
        kb_builder.adjust(*width, repeat=True)

    if addit_lex:
        for button, text in addit_lex.items():
            kb_builder.row(InlineKeyboardButton(text=text, callback_data=button))
    return kb_builder.as_markup()
