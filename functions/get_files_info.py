import os
from google.genai import types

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

def get_files_info(working_directory, directory="."):
    try:
        absolute_directory_path = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(absolute_directory_path, directory))
        is_valid_target_directory = os.path.commonpath([absolute_directory_path, target_directory]) == absolute_directory_path

        if not is_valid_target_directory:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'

        files = []
        for file in os.listdir(target_directory):
            file_path = os.path.normpath(os.path.join(target_directory, file))
            files.append(f"- {file}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}")

        return "\n".join(files)
    except Exception as e:
        return f"Error listing files: {e}"
