import os

from config import MAX_CHARS


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Gets the contents of a file",
        "parameters": {
            "type": "object",
            "properties": {
                "working_dir": {
                    "type": "string",
                    "description": "Working directory path",
                },
                "file_path": {
                    "type": "string",
                    "description": "Path of the file to read from",
                },
            },
        },
    },
}

def get_file_content(working_dir: str, file_path: str) -> str:
    try:
        working_dir_abs_path = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(working_dir_abs_path,file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs_path, target_dir]) == working_dir_abs_path
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        valid_file = os.path.isfile(target_dir)
        if not valid_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"
