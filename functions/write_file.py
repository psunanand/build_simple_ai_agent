import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a specified file path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file that we want to get the content, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="String content that we want to write to a specified file path",
            )
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        absolute_directory_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_directory_path, file_path))
        is_valid_target_file = os.path.commonpath([absolute_directory_path, target_file]) == absolute_directory_path

        print(target_file)
        if not is_valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(absolute_directory_path, exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error writing the file content: {e}"
