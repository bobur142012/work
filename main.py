import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

TOKEN = 'k'
bot = Bot(token=TOKEN)
dp = Dispatcher()

menu_keyboard = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text='Menu')],
        [KeyboardButton(text='About'), KeyboardButton(text='Contact')],
    ], resize_keyboard=True
)

option_kb = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text='Option 1'), KeyboardButton(text='Option 2')],
        [KeyboardButton(text='Back')]
    ], resize_keyboard=True
)

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer('hello, choose an option', reply_markup=menu_keyboard)


@dp.message(F.text == 'Menu')
async def menu_handler(message: Message):
    await message.answer('Options', reply_markup=option_kb)

@dp.message(F.text == 'Back')
async def back_handler(message: Message):
    await message.answer('Options', reply_markup=menu_keyboard)


async def main():
    await dp.start_polling(bot)
    
if __name__ == '__main__':
    asyncio.run(main())
