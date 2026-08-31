import os
import shutil

# Define directory paths
source_dir = "source_folder"
destination_dir = "images_destination"

# Create destination folder automatically if it doesn't exist
if not os.path.exists(destination_dir):
    os.makedirs(destination_dir)

# Scan the source directory and move JPG files
moved_files_count = 0

if os.path.exists(source_dir):
    for filename in os.listdir(source_dir):
        if filename.lower().endswith(".jpg") or filename.lower().endswith(".jpeg"):
            source_path = os.path.join(source_dir, filename)
            destination_path = os.path.join(destination_dir, filename)
            
            # Move the file
            shutil.move(source_path, destination_path)
            print(f"Moved: {filename} -> {destination_dir}/")
            moved_files_count += 1

    print(f"\nTask Complete! Total JPG files moved: {moved_files_count}")
else:
    print(f"Error: Directory '{source_dir}' does not exist. Please create it first.")