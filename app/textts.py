from kittentts import KittenTTS
from app.audio_io import save_temp_wav, convert_wav_to_fifo
from app.utils import log

model = KittenTTS("KittenML/kitten-tts-mini-0.8")


def speak(text):

    log(f"TTS: {text}")

    audio = model.generate(text, voice="Jasper")

    wav_file = save_temp_wav(audio)

    convert_wav_to_fifo(wav_file)