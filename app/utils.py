import os
import time

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}")


def safe_delete(path):
    try:
        os.remove(path)
    except:
        pass