from pathlib import Path
from datetime import datetime

LOG_FILE = Path("history/logs.txt")


def log_file_move(old_path, new_path):
    """
    Logs every file movement.
    """

    LOG_FILE.parent.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as log:

        log.write(
            f"{timestamp} | FROM: {old_path} | TO: {new_path}\n"
        )