import os
import shutil
from logger import log_message

BASE_DIR = os.getcwd()

def organize_files(folder_path):
    try:
        input_dir = os.path.join(BASE_DIR, folder_path)

        for file_name in os.listdir(input_dir):
            file_path = os.path.join(input_dir, file_name)

            if os.path.isfile(file_path):
                extension = file_name.split(".")[-1]

                if extension == "txt":
                    move_file(file_path, "TextFiles")
                elif extension == "csv":
                    move_file(file_path, "CSVFiles")
                elif extension == "log":
                    move_file(file_path, "LogFiles")
                else:
                    log_message(f"Skipped file: {file_name}")

    except Exception as e:
        log_message(f"Error occurred: {e}")

def move_file(file_path, folder_name):
    target_dir = os.path.join(BASE_DIR, folder_name)
    os.makedirs(target_dir, exist_ok=True)

    shutil.move(file_path, target_dir)
    log_message(f"Moved {os.path.basename(file_path)} to {folder_name}")
