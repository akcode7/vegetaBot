import subprocess
from app.config import PICOLM_BIN, PICOLM_MODEL

def generate(text):

    prompt = f"User: {text}\nAssistant:"

    cmd = [
        PICOLM_BIN,
        PICOLM_MODEL,
        "-n", "128"
    ]

    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True
    )

    out, _ = proc.communicate(prompt)

    return out.strip()