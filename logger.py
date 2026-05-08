from datetime import datetime

LOG_FILE = "organizer_log.txt"

def write_log(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"[{datetime.now()}] {message}\n")