
from pathlib import Path
import shutil
import argparse
import logging

logger = logging.getLogger(__name__)


def setup_logging():
    logging.basicConfig(
        filename=Path(__file__).resolve().parent / "organizer.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8"
    )

categories = {
    ".pdf": "Documents",
    ".txt": "Documents",
    ".docx": "Documents",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".xlsx": "Spreadsheets",
    ".xls": "Spreadsheets",
    ".csv": "Spreadsheets",
    ".mp4": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives"
}


def get_unique_path(target):
    if not target.exists() and not target.is_symlink():
        return target

    stem = target.stem
    suffix = target.suffix
    parent = target.parent

    counter = 1

    while True:
        new_target = parent / f"{stem}_{counter}{suffix}"

        if not new_target.exists() and not new_target.is_symlink():
            return new_target

        counter += 1
    

def organize_files(folder, execute=False):
    if not folder.is_dir():
        print(f"Error: Invalid directory: {folder}")
        return

    moved = 0
    skipped = 0
    planned = 0
    failed = 0

    for file in list(folder.iterdir()):
        if not file.is_file() or file.is_symlink():
            continue

        extension = file.suffix.lower()
        category = categories.get(extension, "Others")

        destination = folder / category
        target = get_unique_path(destination / file.name)

        if target.name != file.name:
            print(f"Name conflict: {file.name} -> {target.name}")

        if execute:
            try:
                destination.mkdir(exist_ok=True)
                shutil.move(str(file), str(target))
                logger.info(f"Moved: {file.resolve()} -> {target.resolve()}")

                print(f"Moved: {file.name} -> {category}/{target.name}")
                moved += 1

            except OSError as error:
                print(f"Failed: {file.name} | {error}")
                logger.error(f"Failed: {file} | {error}")
                failed += 1
        else:
            print(f"[PREVIEW] {file.name} -> {category}/{target.name}")
            planned += 1

    print("\n--- Summary ---")
    print(f"Planned: {planned}")
    print(f"Moved: {moved}")
    print(f"Skipped: {skipped}")
    print(f"Failed: {failed}")
    if execute:
        logger.info(
            f"Summary: Moved={moved}, "
            f"Skipped={skipped}, Failed={failed}"
        )
    if not execute:
        print("\nPreview only. Use --execute to move files.")


def main():
    parser = argparse.ArgumentParser(
        description="Automatically organize files by type."
    )

    parser.add_argument(
        "folder",
        type=Path,
        help="Directory to organize"
    )

    parser.add_argument(
        "--execute",
        action="store_true",
        help="Actually move files instead of previewing"
    )

    args = parser.parse_args()
    if args.execute:
        setup_logging()

    organize_files(args.folder, args.execute)


if __name__ == "__main__":
    main()
