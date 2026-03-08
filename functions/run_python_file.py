import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

    valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    if not valid_target_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_path]
    if args:
        command.extend(args)

    try:
        completed_command = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output_str = ""
        if completed_command.returncode != 0:
            output_str += f"\nProcess exited with code {completed_command.returncode}"
        if completed_command.stdout == None and completed_command.stderr == None:
            output_str += f"\nNo output produced."
        output_str += f"\nSTDOUT: {completed_command.stdout}"
        output_str += f"\nSTDERR: {completed_command.stderr}"
        return output_str.strip()
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file at given filepath.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                    ),
                description="Optional arguments to be added to command passed to subprocess.run() statement.",
            ),
        },
    ),
)