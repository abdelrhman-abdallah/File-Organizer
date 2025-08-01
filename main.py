import os
import shutil
import logging
from logging.handlers import RotatingFileHandler

directory = os.path.join(os.path.expanduser("~"), "Downloads")

extensions_folder_dict = {
    ".csv": "Documents",
    ".dim": "Images",
    ".data": "Images",
    ".docx": "Documents",
    ".html": "Code_Files",
    ".js": "Code_Files",
    ".lnk": "Apps",
    ".ovr": "Images",
    ".pdf": "Documents",
    ".png": "Images",
    ".txt": "Text",
    ".xlsx": "Documents",
    ".xml": "Code_Files",
    ".dll": "Apps",
    ".exe": "Apps",
    ".geojson": "Code_Files",
    ".ipynb": "Code_Files",
    ".jpeg": "Images",
    ".jpg": "Images",
    ".json": "Code_Files",
    ".kmz": "Code_Files",
    ".mkv": "Videos",
    ".mp4": "Videos",
    ".msi": "Apps",
    ".pptx": "Documents",
    ".rar": "Compressed_Files",
    ".torrent": "Compressed_Files",
    ".ts": "Code_Files",
    ".wmv": "Videos",
    ".xls": "Documents",
    ".yaml": "Code_Files",
    ".zip": "Compressed_Files",
}


# Set up logging
log_formatter = logging.Formatter(
    fmt="%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("FileOrganizer")
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(log_formatter)
logger.addHandler(console_handler)

file_log_path = os.path.join(directory, "file_organizer.log")
file_log_handler = RotatingFileHandler(
    file_log_path, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
)
file_log_handler.setLevel(logging.DEBUG)
file_log_handler.setFormatter(log_formatter)
logger.addHandler(file_log_handler)


def main():
    logger.info("Starting file organization on %s", directory)
    try:
        entries = os.listdir(directory)
    except Exception as e:
        logger.error("Failed to list directorty: %s", e, exc_info=True)
        return

    for entry in entries:
        file_path = os.path.join(directory, entry)
        if os.path.isfile(file_path):
            file_extension = os.path.splitext(entry)[1].lower()
            if file_extension in extensions_folder_dict:
                destination_folder = os.path.join(
                    directory, extensions_folder_dict[file_extension]
                )
                try:
                    if not os.path.exists(destination_folder):
                        os.makedirs(destination_folder)
                        logger.info("Created folder: %s", destination_folder)
                    else:
                        logger.debug(
                            "Folder already exists: %s, Preparing to move%s",
                            destination_folder,
                            entry,
                        )
                    shutil.move(file_path, destination_folder)
                    logger.info("Moved %s entry to %s", entry, destination_folder)
                except Exception as e:
                    logger.error(
                        "Failed to move %s to %s: %s",
                        entry,
                        destination_folder,
                        e,
                        exc_info=True,
                    )
            else:
                logger.debug("No matching folder for %s, skipping.", entry)
        else:
            logger.debug("Skipping non-file entry: %s", entry)

    logger.info("File organization completed.")


if __name__ == "__main__":
    main()
