
# File Organizer

A lightweight Python automation tool that automatically
organizes files into categorized directories based on
their extensions.

## Overview

File Organizer simplifies repetitive file management
tasks while preserving existing files and providing
a preview before making changes.

## Features

- Automatic file classification
- Automatic directory creation
- Safe dry-run mode enabled by default
- Duplicate filename resolution
- Case-insensitive extension handling
- Filesystem exception handling
- Timestamped operation logging
- Command-line interface
- 12 passing automated unit tests
- No external dependencies

## Supported Categories

| Category | Extensions |
|---|---|
| Documents | PDF, TXT, DOCX |
| Images | JPG, JPEG, PNG, GIF |
| Spreadsheets | XLSX, XLS, CSV |
| Videos | MP4, AVI, MKV |
| Archives | ZIP, RAR, 7Z |
| Others | Unrecognized extensions |

## Requirements

- Python 3
- Tested on Windows with Python 3.14.5

No third-party packages are required.

## Usage

Display help:

    python organizer.py --help

Preview file organization:

    python organizer.py "path/to/folder"

Execute file organization:

    python organizer.py "path/to/folder" --execute

## Duplicate Handling

Existing files are preserved by assigning unique
filenames to incoming files.

Example:

    report.pdf
    report_1.pdf
    report_2.pdf

## Logging

Actual file movements and filesystem errors are
recorded in organizer.log with timestamps.

## Testing

Run the automated test suite:

    python -m unittest test_organizer -v

Test results: 12/12 passed.

## Limitations

- Only processes files in the specified directory.
- File categories are predefined.
- No automatic undo functionality.
- Concurrent filesystem modifications are unsupported.
- Back up important files before execution.

## Technologies

- Python
- pathlib
- shutil
- argparse
- logging
- unittest
- Git

## Potential Applications

- Business document organization
- Download folder management
- Digital asset categorization
- Repetitive administrative workflows

## Author

Muhammad Daniyal

Computer Science Student | Python Automation |
Software Development
