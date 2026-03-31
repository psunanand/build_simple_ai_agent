import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute in python with optinal arguments a specified file path, relative to the working directory and return its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file that we want to get the content, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optinal list of string arguments to pass to the python file",
                items=types.Schema(
                    type=types.Type.STRING,
                )
            )
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_directory_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_directory_path, file_path))
        is_valid_target_file = os.path.commonpath([absolute_directory_path, target_file]) == absolute_directory_path

        if not is_valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args:
            command.extend(command)

        response = subprocess.run(command, cwd=absolute_directory_path, capture_output=True, text=True, timeout=30)

        output = []

        return_code = response.returncode
        stdout = response.stdout
        stderr = response.stderr

        if return_code != 0:
            output.append(f"Process exited with code {return_code}")

        if not stdout and not stderr:
            output.append("No output!")

        if stdout:
            output.append(f"STDOUT: {stdout}")

        if stderr:
            output.append(f"STDERR: {stderr}")

        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"
