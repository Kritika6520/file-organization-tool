from email.mime import message
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from core.scanner import scan_folder
from core.classifier import classify_file
from core.organizer import organize_file
from core.reporter import Report
from core.logger import log_file_move
from core.history import save_history
from core.undo import undo_last_organization


class SmartFileOrganizerGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Smart File Organizer")
        self.root.geometry("850x650")

        frame = ttk.Frame(root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="📂 Smart File Organizer",
                  font=("Segoe UI", 20, "bold")).pack(pady=10)

        ttk.Label(frame, text="Selected Folder").pack(anchor="w")

        row = ttk.Frame(frame)
        row.pack(fill="x", pady=5)

        self.folder_entry = ttk.Entry(row)
        self.folder_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        ttk.Button(row, text="Browse",
                   command=self.browse_folder).pack(side="right")

        self.status = ttk.Label(frame, text="🟢 Ready")
        self.status.pack(anchor="w", pady=10)

        self.progress = ttk.Progressbar(frame, mode="determinate")
        self.progress.pack(fill="x", pady=10)

        button_frame = ttk.Frame(frame)
        button_frame.pack(pady=10)

        ttk.Button(
            button_frame,
            text="Organize Files",
            command=self.organize_files
        ).pack(side="left", padx=10)

        ttk.Button(
            button_frame,
            text="Undo Last Organization",
            command=self.undo_last
        ).pack(side="left", padx=10)

        ttk.Label(frame,
                  text="Organization Report",
                  font=("Segoe UI", 11, "bold")).pack(anchor="w")

        self.report_box = tk.Text(frame, height=18)
        self.report_box.pack(fill="both", expand=True)

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_entry.delete(0, tk.END)
            self.folder_entry.insert(0, folder)
            self.status.config(text="📂 Folder Selected")

    def organize_files(self):
        folder = self.folder_entry.get().strip()

        if not folder:
            messagebox.showwarning("Folder", "Please select a folder.")
            return

        try:
            report = Report()
            files = scan_folder(folder)

            if not files:
                messagebox.showinfo("Info", "No files found.")
                return

            self.progress["maximum"] = len(files)
            self.progress["value"] = 0

            self.report_box.delete("1.0", tk.END)

            for index, file in enumerate(files, start=1):

                parent, sub = classify_file(file)

                old_path, new_path = organize_file(
                    file,
                    parent,
                    sub
                )

                report.update(parent)
                log_file_move(old_path, new_path)
                save_history(old_path, new_path)

                self.progress["value"] = index
                self.root.update_idletasks()

            self.status.config(text="✅ Organization Complete")
            self.report_box.insert("1.0", report.generate_report())

            messagebox.showinfo("Success",
                                "Files organized successfully!")

        except Exception as e:
            self.status.config(text="❌ Error")
            messagebox.showerror("Error", str(e))

    def undo_last(self):

        success, message = undo_last_organization()

        if success:

            self.status.config(text="↩️ Undo Complete")

            self.report_box.delete("1.0", tk.END)
            self.report_box.insert(tk.END, message)

            messagebox.showinfo(
                "Undo",
                message
            )

        else:

            messagebox.showwarning(
                "Undo",
                message
            )
