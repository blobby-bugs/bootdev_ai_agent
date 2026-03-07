import os

def get_files_info(working_directory, directory="."):
    
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, directory))

    valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    if not valid_target_path:
        return f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory."
    if not os.path.isdir(target_path):
        return f"Error: \"{directory}\" is not a directory"
    
    try:
        dir_contents = ""
        for f in os.listdir(target_path):
            file = os.path.join(target_path, f)
            file_size = os.path.getsize(file)
            is_dir = os.path.isdir(file)
            dir_contents += f"\n- {f}: file_size={file_size} bytes, is_dir={is_dir}"
        return dir_contents.strip()
    except Exception as e:
        return f"Error: Failed to read \"{directory}\": {e}"


