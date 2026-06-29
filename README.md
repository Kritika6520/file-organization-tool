#  Smart File Organizer

A Python desktop application that automatically organizes files into structured folders based on filename keywords and file extensions. The application provides a simple graphical interface, tracks file movements, generates organization reports, and supports undo functionality.

---

##  Features

-  Automatically organizes files by file type and filename keywords
-  Creates folders automatically if they do not exist
-  User-friendly desktop interface built with Tkinter
-  Displays an organization report after processing files
-  Progress bar to track file organization
-  Logs every file movement
-  Stores operation history
-  Undo the last organization operation
-  Prevents duplicate filename conflicts

---

##  Technologies Used

- Python 3
- Tkinter
- pathlib
- shutil
- JSON
- Object-Oriented Programming (OOP)

---

##  Project Structure

```
smart-file-organizer/
│
├── core/
│   ├── scanner.py
│   ├── classifier.py
│   ├── organizer.py
│   ├── reporter.py
│   ├── logger.py
│   ├── history.py
│   ├── undo.py
│   └── config.py
│
├── gui/
│   └── app.py
│
├── history/
│   ├── logs.txt
│   └── history.json
│
├── main.py
├── requirements.txt
└── README.md
```

---

##  How It Works

1. Select a folder using the **Browse** button.
2. Click **Organize Files**.
3. The application:
   - Scans all files in the selected folder.
   - Classifies files using keywords and extensions.
   - Creates folders automatically.
   - Moves files to their appropriate locations.
   - Records logs and history.
   - Displays an organization report.
4. Click **Undo Last Organization** to restore files to their original locations.

---

## Future Improvements

- AI-based file classification
- Drag and drop support
- Real-time folder monitoring
- Custom organization rules
- Dark mode
- Export reports as PDF or CSV
- Duplicate file detection using file hashing

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/smart-file-organizer.git
```

Navigate to the project directory:

```bash
cd smart-file-organizer
```

Run the application:

```bash
python main.py
```

---

##  Learning Outcomes

This project helped me strengthen my understanding of:

- Object-Oriented Programming
- File handling in Python
- GUI development using Tkinter
- Exception handling
- JSON data management
- Modular software architecture
- Logging and undo mechanisms

---
