from aiogram import Bot, Dispatcher
import asyncio
from aiogram.filters import CommandStart

TOKEN = '8591507570:AAHwAu7bfsmwI0jjFBbMwWommBbpsIFOqdk'
dp = Dispatcher()
@dp.message(CommandStart())
async def start(message):
    await message.answer('Привет')

asyncio.run(dp.start_polling(Bot(token=TOKEN)))
print('new')
print('new2')
git = 1