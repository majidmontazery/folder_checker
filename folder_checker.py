import os
import shutil

# -----------------------------
# FUNCTION: Create a folder based on file extension
# If the file has no extension, it creates a folder named 'no_extension'
# -----------------------------
def create_folder(path:str,extension:str) -> str:
    """Create a folder that is named after the extension of the file passed in"""
    # Remove the dot from the extension and convert to lowercase
    folder_name: str = extension[1:].lower() if extension else "no_extension"
    folder_path = os.path.join(path, folder_name)

    # If the folder does not exist, create it
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    return folder_path
# -----------------------------
# FUNCTION: Sort files in the given folder
# Moves each file into a folder based on its extension
# -----------------------------

def sort_files(source_path: str):
    """Sorts files in folder path"""

    for root_dir, sub_dir , filenames in os.walk(source_path):
        for filename in filenames:
            # Full path of the current file
            file_path: str = os.path.join(root_dir, filename)
            # Extract file extension
            extension: str = os.path.splitext(filename)[1]
            if extension :
                # Create target folder based on extension
                target_folder: str = create_folder(source_path, extension)
                # Full path for the file in the target folder
                target_path: str = os.path.join(target_folder,filename)
                # Move the file to the target folder
                shutil.move(file_path, target_path)

# -----------------------------
# FUNCTION: Remove empty folders
# Checks all subfolders and deletes them if they are empty
# -----------------------------
def remove_empty_folders(source_path: str):
    """Removes empty folders"""
    # Use topdown=False to remove subfolders before parent folders
    for root_dir, sub_dir , filenames in os.walk(source_path,topdown=False):
        for current_dir in sub_dir:
            folder_path: str = os.path.join(root_dir, current_dir)

            if not os.listdir(folder_path):
                os.rmdir(folder_path)
# -----------------------------
# MAIN FUNCTION: Ask user for folder path and sort files
# -----------------------------
def main():
    user_input: str = input("Enter the folder path: ")
    # Check if the entered path exists
    if os.path.exists(path=user_input):
        sort_files(source_path=user_input)
        remove_empty_folders(source_path=user_input)
        print("Files sorted successfully")
    else:
        print("Invalid path,please provide a valid path")

# -----------------------------
# RUN THE PROGRAM
# Only runs main() if this file is executed directly
# -----------------------------
if __name__ == "__main__":
    main()