import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

    valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    if not valid_target_path:
        return f"Error: Cannot read \"{file_path}\" as it is outside the permitted working directory."
    if not os.path.isfile(target_path):
        return f"Error: File not found or is not a regular file: \"{file_path}\""
    
    try:
        with open(target_path, "r") as file:
            file_contents = file.read(MAX_CHARS)
            if file.read(1):
                file_contents += f"[...File \"{file_path}\" truncated at {MAX_CHARS} characters]"

        return file_contents
    except Exception as e:
        return f"Error: Could not read file. {e}"