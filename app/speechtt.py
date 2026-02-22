import subprocess
from app.config import WHISPER_BIN, WHISPER_MODEL

def transcribe(wav_path):

    cmd = [
        WHISPER_BIN,
        "-m", WHISPER_MODEL,
        "-f", wav_path,
        "-nt"
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    return result.stdout.strip()