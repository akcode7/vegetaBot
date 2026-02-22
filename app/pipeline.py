from app.llm import generate
from app.tts import speak
from app.utils import log


def process_text(user_text):

    log(f"USER: {user_text}")

    reply = generate(user_text)

    log(f"AI: {reply}")

    speak(reply)