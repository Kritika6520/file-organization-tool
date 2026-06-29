"""
Configuration file for Smart File Organizer.
Contains file categories and filename keywords.
"""

# Folder names based on file extensions
SUB_FOLDER_MAP = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",

    ".pdf": "PDFs",

    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",

    ".ppt": "Presentations",
    ".pptx": "Presentations",

    ".xls": "Spreadsheets",
    ".xlsx": "Spreadsheets",
    ".csv": "Spreadsheets",

    ".mp4": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",

    ".mp3": "Music",
    ".wav": "Music",

    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",

    ".py": "Python",
    ".js": "JavaScript",
    ".html": "HTML",
    ".css": "CSS",

    ".exe": "Applications"
}


# Folder names based on keywords in filenames 
PARENT_FOLDER_MAP = {
    "resume": "Career",
    "cv": "Career",

    "invoice": "Bills",
    "receipt": "Bills",
    "bill": "Bills",

    "assignment": "College",
    "notes": "College",
    "project": "Projects",
    "practical": "College",
    "syllabus": "College",

    "python": "Coding",
    "javascript": "Coding",
    "java": "Coding",
    "html": "Coding",
    "css": "Coding",
    "sql": "Coding",

    "certificate": "Certificates",

    "photo": "Photos",
    "screenshot": "Screenshots"
}

# Default folder if nothing matches
DEFAULT_FOLDER = "Others"

# Higher number = Higher Priority

CATEGORY_PRIORITY = {
    "Career": 100,
    "Bills": 90,
    "College": 80,
    "Projects": 70,
    "Coding": 60,
    "Certificates": 50,
    "Photos": 40,
    "Screenshots": 30
}