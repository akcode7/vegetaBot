import os
import subprocess
import uuid
from app.config import FIFO_PATH

TEMP_DIR = "/tmp"

def ensure_fifo():
    if not os.path.exists(FIFO_PATH):
        os.mkfifo(FIFO_PATH)


def convert_wav_to_fifo(wav_file):

    cmd = [
        "ffmpeg",
        "-y",
        "-i", wav_file,
        "-f", "s16le",
        "-ar", "48000",
        "-ac", "2",
        "-"
    ]

    with open(FIFO_PATH, "wb") as fifo:
        subprocess.run(cmd, stdout=fifo)


def save_temp_wav(audio_array, sr=24000):

    import soundfile as sf

    filename = os.path.join(TEMP_DIR, f"{uuid.uuid4()}.wav")

    sf.write(filename, audio_array, sr)

    return filename