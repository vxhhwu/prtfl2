from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from aiogram.filters import CommandStart, Command, Filter
from aiogram.enums import ChatAction
import asyncio
from aiogram.fsm.context import FSMContext
from random import randint
import app2.kb as kb

router = Router()

passwords8 = ['aB7kLm2p',
    'Qw3rT5yU',
    'Zx9cVbN1',
    'Fg4hJkL6',
    'Rt8yU2iP', 
    'Mn0bVcXz',
    'Lk9jH4gF',
    'Ds7aQw3e',
    'Po2iUyT6',
    'Kl1oIu8Y',
    'Jh5gFd3S',
    'Az2sXw1E',
    'Rc4vBn7M',
    'Qw6eRt9Y',
    'Uy8iOp0L',
    'Tz5xGv2B',
    'Nm1qWe4R',
    'Hj7kLp9Z',
    'Vb3cXz6C',
    'Fa4dSg1H',
    'Yt2uIo7P',
    'Ed5rFg8J',
    'Wq3eRt0Y',
    'Kj9hGf2D',
    'Lp6oIu1Z',
    'Mn8bVc4X',
    'Qw1eR5tY',
    'Za2sX3cD',
    'Fg7hJ9kL',
    'Ty4uI6oP'
]

passwords4 = ['aB7k',
    'Qw3r',
    'Zx9c',
    'Fg4h',
    'Rt8y', 
    'Mn0b',
    'Lk9j',
    'Ds7a',
    'Po2i',
    'Kl1o',
    'Jh5g',
    'Az2s',
    'Rc4v',
    'Qw6e',
    'Uy8i',
    'Tz5x',
    'Nm1q',
    'Hj7k',
    'Vb3c',
    'Fa4d',
    'Yt2u',
    'Ed5r',
    'Wq3e',
    'Kj9h',
    'Lp6o',
    'Mn8b',
    'Qw1e',
    'Za2s',
    'Fg7h',
    'Ty4u'
]

passwords6 = ['aB7kLm',
    'Qw3rT5',
    'Zx9cVb',
    'Fg4hJk',
    'Rt8yU2', 
    'Mn0bVc',
    'Lk9jH4',
    'Ds7aQw',
    'Po2iUy',
    'Kl1oIu',
    'Jh5gFd',
    'Az2sXw',
    'Rc4vBn',
    'Qw6eRt',
    'Uy8iOp',
    'Tz5xGv',
    'Nm1qWe',
    'Hj7kLp',
    'Vb3cXz',
    'Fa4dSg',
    'Yt2uIo',
    'Ed5rFg',
    'Wq3eRt',
    'Kj9hGf',
    'Lp6oIu',
    'Mn8bVc',
    'Qw1eR5',
    'Za2sX3',
    'Fg7hJ9',
    'Ty4uI6'
]

@router.message(CommandStart())
async def hello(message: Message):
    await message.bot.send_chat_action(chat_id=message.from_user.id, action=ChatAction.TYPING)
    await asyncio.sleep(0.5)
    await message.reply(f'Привет, {message.from_user.first_name}!\nС этим ботом ты сможешь сгенерировать пароль :)')
    await message.answer('Используй /password для выбора длины пароля')

@router.message(Command("password"))
async def gen_pswrd(message: Message):
    await message.answer('Выберите длину пароля', reply_markup=kb.pswd_len)

@router.callback_query(F.data == '8pswd')
async def pswd_8(callback: CallbackQuery):
    idx = randint(0, len(passwords8)-1)
    await callback.message.edit_text(f'🔐 Вот ваш 8-значный пароль: {passwords8[idx]}')

@router.callback_query(F.data == '6pswd')
async def pswd_6(callback: CallbackQuery):
    idx = randint(0, len(passwords6)-1)
    await callback.message.edit_text(f'🔐 Вот ваш 6-значный пароль: {passwords6[idx]}')

@router.callback_query(F.data == '4pswd')
async def pswd_4(callback: CallbackQuery):
    idx = randint(0, len(passwords4)-1)
    await callback.message.edit_text(f'🔐 Вот ваш 4-значный пароль: {passwords4[idx]}')