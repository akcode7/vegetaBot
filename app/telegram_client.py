import os
from pyrogram import Client
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import AudioPiped
from app.config import *

class TelegramCall:

    def __init__(self):

        if not os.path.exists(FIFO_PATH):
            os.mkfifo(FIFO_PATH)

        self.client = Client(
            SESSION,
            api_id=API_ID,
            api_hash=API_HASH
        )

        self.calls = PyTgCalls(self.client)

    async def start(self):

        await self.client.start()
        await self.calls.start()

        await self.calls.join_group_call(
            GROUP_ID,
            AudioPiped(FIFO_PATH)
        )

        print("✅ Joined Telegram Voice Chat")