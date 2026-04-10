import os
import shutil

os.makedirs("C:/Users/hussa/python/test_folder", exist_ok=True)
open("C:/Users/hussa/python/test_folder/notes.txt", "w").close()
open("C:/Users/hussa/python/test_folder/todo.txt", "w").close()
open("C:/Users/hussa/python/test_folder/script.py", "w").close()
print("Folder and files created!")

folders = {
    ".txt": "TextFiles",
    ".png": "Images",
    ".jpg": "Images"
}

source_folder = "C:/Users/hussa/python/test_folder"

for file in os.listdir(source_folder):
    if os.path.isfile(f"{source_folder}/{file}"):  # ← skip folders!
        name, ext = os.path.splitext(file)
        print(f"File: {file}, Extension: {ext}")

        if ext in folders:
            dest_folder = folders[ext]
            os.makedirs(f"{source_folder}/{dest_folder}", exist_ok=True)
            shutil.move(
                f"{source_folder}/{file}",
                f"{source_folder}/{dest_folder}/{file}"
            )
            print(f"Moved {file} to {dest_folder}")
