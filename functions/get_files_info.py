import os
from google import genai
from google.genai import types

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


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)