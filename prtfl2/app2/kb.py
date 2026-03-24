from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

pswd_len = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text='4 значный пароль', callback_data='4pswd'),
        InlineKeyboardButton(text='6 значный пароль', callback_data='6pswd')
    ],
    [
        InlineKeyboardButton(text='8 значный пароль', callback_data='8pswd')
    ]
])
# допиши кнопки выбора длины пароля