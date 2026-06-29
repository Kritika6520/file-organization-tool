from config import (
    PARENT_FOLDER_MAP,
    SUB_FOLDER_MAP,
    CATEGORY_PRIORITY,
    DEFAULT_FOLDER
)


def classify_file(file_path):

    filename = file_path.stem.lower()
    extension = file_path.suffix.lower()

    matched_categories = []

    # Find all keyword matches
    for keyword, category in PARENT_FOLDER_MAP.items():
        if keyword in filename:
            matched_categories.append(category)

    # Decide parent folder
    if matched_categories:

        parent_folder = max(
            matched_categories,
            key=lambda category: CATEGORY_PRIORITY.get(category, 0)
        )

        sub_folder = SUB_FOLDER_MAP.get(extension)

    else:

        if extension in SUB_FOLDER_MAP:
            parent_folder = SUB_FOLDER_MAP[extension]
            sub_folder = None
        else:
            parent_folder = DEFAULT_FOLDER
            sub_folder = None

    return parent_folder, sub_folder