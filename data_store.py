import time
from data_collector import collect_bdu_data

CACHE = {"text": "", "timestamp": 0}
REFRESH_INTERVAL = 50  # seconds

def get_bdu_text():
    now = time.time()

    if now - CACHE["timestamp"] > REFRESH_INTERVAL:
        CACHE["text"] = collect_bdu_data()
        CACHE["timestamp"] = now

    return CACHE["text"]
