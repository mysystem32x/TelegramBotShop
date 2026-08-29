import asyncio, os
import logging
from aiogram import Dispatcher, Bot

from app.handlers import router

from dotenv import load_dotenv

load_dotenv()

dp = Dispatcher()

async def main() -> None:
    bot = Bot(token=os.getenv("TOKEN_BOT") or "")
    dp.include_router(router=router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
