'''from core.scanner import scan_folder
from core.classifier import classify_file
from core.organizer import organize_file
from core.reporter import Report
from core.logger import log_file_move
from core.history import save_history

report = Report()

folder = input("Enter folder path: ")

files = scan_folder(folder)

print("\nClassification Results:\n")

for file in files:

    try:

        parent, sub = classify_file(file)

        old_location, new_location = organize_file(
            file,
            parent,
            sub
        )

        report.update(parent)

        log_file_move(old_location, new_location)

        save_history(old_location, new_location)

        print(f"✓ {file.name}")

    except Exception as e:
        print(f"✗ {file.name}: {e}")

print(report.generate_report())
'''
import tkinter as tk

from gui.app import SmartFileOrganizerGUI

root = tk.Tk()

app = SmartFileOrganizerGUI(root)

root.mainloop()