import asyncio
from app.telegram_client import TelegramCall
from app.pipeline import process_text

async def main():

    tg = TelegramCall()

    await tg.start()

    print("🎙️ AI Call Running")

    # TEMP: manual input
    while True:

        text = input("You: ")

        process_text(text)


asyncio.run(main())