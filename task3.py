import os
import shutil

source_folder = "photos"
destination_folder = "jpg_files"


os.makedirs(destination_folder, exist_ok=True)


if not os.path.exists(source_folder):
    print(f"Error: Source folder '{source_folder}' not found.")
else:
    moved = []

    for file in os.listdir(source_folder):
        if file.lower().endswith(".jpg"):         
            src = os.path.join(source_folder, file)
            dst = os.path.join(destination_folder, file)

          
            if os.path.exists(dst):
                print(f"Skipped (already exists): {file}")
                continue

            shutil.move(src, dst)
            moved.append(file)

  
    if moved:
        print(f"{len(moved)} JPG file(s) moved: {', '.join(moved)}")
    else:
        print("No JPG files found to move.")