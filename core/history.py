import json
from pathlib import Path
from datetime import datetime

HISTORY_FILE = Path("history/history.json")


def save_history(old_path, new_path):
    """
    Saves every file movement for Undo.
    """

    HISTORY_FILE.parent.mkdir(exist_ok=True)

    if HISTORY_FILE.exists():

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

    else:
        history = []

    history.append({
        "file_name": Path(old_path).name,
        "old_path": str(old_path),
        "new_path": str(new_path),
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)