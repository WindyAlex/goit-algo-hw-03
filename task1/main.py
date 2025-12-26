import os
import sys
import shutil


def get_extension(filename):
    ext = os.path.splitext(filename)[1]
    if ext:
        return ext[1:]
    return "no extension"


def copy_file(file_path, dest_dir):
    ext_folder = get_extension(os.path.basename(file_path))
    target_dir = os.path.join(dest_dir, ext_folder)

    try:
        os.makedirs(target_dir, exist_ok=True)
        shutil.copy(file_path, target_dir)
    except Exception:
        print("Error of copying file:", file_path)


def process_directory(source_dir, dest_dir):
    try:
        items = os.listdir(source_dir)
    except Exception:
        print("Invalid access to directory: ", source_dir)
        return

    for item in items:
        path = os.path.join(source_dir, item)

        if os.path.isdir(path):
            process_directory(path, dest_dir)
        elif os.path.isfile(path):
            copy_file(path, dest_dir)


def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <source_dir> <dest_dir>")
        return

    source_dir = sys.argv[1]
    dest_dir = sys.argv[2] if len(sys.argv) > 2 else "dist"

    if not os.path.isdir(source_dir):
        print("Source directory is not exist")
        return

    os.makedirs(dest_dir, exist_ok=True)
    process_directory(source_dir, dest_dir)


main()
