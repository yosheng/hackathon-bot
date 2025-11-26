import asyncio
import os

from telegram import Bot

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

bot = Bot(token=TOKEN)


async def main():

    await bot.sendMessage(
        chat_id=CHAT_ID,
        text=msg,
        parse_mode="HTML"
    )


if __name__ == '__main__':
    asyncio.run(main())
