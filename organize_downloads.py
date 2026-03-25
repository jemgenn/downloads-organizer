from pathlib import Path
import shutil

source_folder = Path.home() / "Downloads"

#define categories and their associated file extensions
categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".svg"],
    "PDFs": [".pdf"],
    "Documents": [".txt", ".doc", ".docx"],
    "Spreadsheets": [".csv", ".xlsx"],
    "Archives": [".zip", ".rar", ".7z"],
    "Audio": [".mp3", ".wav"],
    "Video": [".mp4", ".mov"],
}

#flatten the categories into a lookup map
extension_map = {
    extension: category
    for category, extensions in categories.items()
    for extension in extensions
}

def get_unique_destination(path: Path) -> Path:
     """
    If a file already exists at the destination, append (1), (2), etc.
    until a unique filename is found.
    """
     counter = 1
     new_path = path
     
     while new_path.exists():
        new_path = path.with_name(f"{path.stem} ({counter}){path.suffix}")
        counter += 1
     
     return new_path

#loop through every item in the source folder
for item in source_folder.iterdir():
    #skip things that are not files
    if not item.is_file():
        continue

    print(f"Processing: {item.name}")

    extension = item.suffix.lower()
    category = extension_map.get(extension, "Other")

    destination_folder = source_folder / category
    destination_folder.mkdir(exist_ok=True)

    destination_file = destination_folder / item.name

    destination_file = get_unique_destination(destination_file)

    shutil.move(str(item), str(destination_file))

    print(f"Moved {item.name} -> {category}")