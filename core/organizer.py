from pathlib import Path
import shutil

def get_unique_filename(destination_folder, filename):
    """
    Returns a unique filename if a file with the same
    name already exists.
    """

    file_path = destination_folder / filename

    if not file_path.exists():
        return file_path

    stem = file_path.stem
    suffix = file_path.suffix

    counter = 1

    while True:

        new_name = f"{stem} ({counter}){suffix}"

        new_path = destination_folder / new_name

        if not new_path.exists():
            return new_path

        counter += 1

def organize_file(file_path, parent_folder, sub_folder=None):
    """
    Moves a file into its destination folder.

    Parameters:
        file_path (Path)
        parent_folder (str)
        sub_folder (str or None)

    Returns:
        Path of the moved file.
    """

    # Original folder where the file exists
    source_folder = file_path.parent

    # Parent destination
    destination = source_folder / parent_folder

    # Add subfolder if needed
    if sub_folder:
        destination = destination / sub_folder

    # Create folder(s) if they don't exist
    destination.mkdir(parents=True, exist_ok=True)

    # Final destination path
    new_file_path = get_unique_filename(
    destination,
    file_path.name
)
    # Move file
    original_path = file_path

    shutil.move(str(original_path), str(new_file_path))

    return original_path, new_file_path