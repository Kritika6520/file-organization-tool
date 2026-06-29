import json
import shutil
from pathlib import Path

HISTORY_FILE = Path("history/history.json")


def undo_last_organization():

    if not HISTORY_FILE.exists():
        return False, "No history file found."

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        history = json.load(file)

    if len(history) == 0:
        return False, "Nothing to undo."

    # Undo in reverse order
    for record in reversed(history):

        old_path = Path(record["old_path"])
        new_path = Path(record["new_path"])

        if new_path.exists():

            old_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            shutil.move(
                str(new_path),
                str(old_path)
            )

    # Clear history after successful undo
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file, indent=4)

    return True, "Undo completed successfully!"