import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes a file to disk",
        "parameters": {
            "type": "object",
            "properties": {
                "working_dir": {
                    "type": "string",
                    "description": "Working directory path",
                },
                "file_path": {
                    "type": "string",
                    "description": "Path of the file to write",
                },
                "content": {
                    "type": "string",
                    "description": "Content to include in the file that is written",
                },
            },
        },
    },
}

def write_file(working_dir: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs_path = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(working_dir_abs_path,file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs_path, target_dir]) == working_dir_abs_path
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)
        with open(target_dir, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
