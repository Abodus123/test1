from aiogram import Bot, Dispatcher
import asyncio

TOKEN = '8591507570:AAHwAu7bfsmwI0jjFBbMwWommBbpsIFOqdk'
dp = Dispatcher()
@dp.message(commands=["start"])
async def start(message):
    await message.answer('Hello')

asyncio.run(dp.start_polling(Bot(token=TOKEN)))