from pathlib import Path


def scan_folder(folder_path):
    """
    Scans the selected folder and returns a list of all files.
    Subfolders are ignored.
    """

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder '{folder_path}' does not exist.")

    if not folder.is_dir():
        raise NotADirectoryError(f"'{folder_path}' is not a folder.")

    files = []

    for item in folder.iterdir():
        if item.is_file():
            files.append(item)

    return files