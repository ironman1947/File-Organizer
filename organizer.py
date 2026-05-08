import os
import shutil
from logger import write_log
from duplicates import find_duplicates

# File type categories
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
    "Programs": [".exe", ".msi"],
}

def organize_files(target_dir):
    if not os.path.exists(target_dir):
        print(f"Error: Directory '{target_dir}' not found.")
        return

    write_log(f"Started organizing directory: {target_dir}")
    print(f"Organizing files in {target_dir}...")

    # Organize files into category folders
    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)
        
        # Skip directories, only process files
        if os.path.isdir(file_path):
            continue
            
        _, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        moved = False
        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                dest_dir = os.path.join(target_dir, category)
                os.makedirs(dest_dir, exist_ok=True)
                
                dest_path = os.path.join(dest_dir, filename)
                shutil.move(file_path, dest_path)
                
                write_log(f"Moved {filename} to {category}")
                moved = True
                break
                
        # If it doesn't match any category, move to 'Others'
        if not moved:
            dest_dir = os.path.join(target_dir, "Others")
            os.makedirs(dest_dir, exist_ok=True)
            shutil.move(file_path, os.path.join(dest_dir, filename))
            write_log(f"Moved {filename} to Others")

    print("Checking for duplicates...")
    dupes = find_duplicates(target_dir)
    
    if dupes:
        print(f"Found {len(dupes)} duplicate files! Check organizer_log.txt for details.")
    else:
        print("No duplicates found.")

    print("Done! Files have been organized.")

if __name__ == "__main__":
    folder_to_organize = input(r"Enter folder path to organize (e.g., C:\Users\YourName\Downloads): ")
    organize_files(folder_to_organize)