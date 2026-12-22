import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "working_dir": {
                    "type": "string",
                    "description": "Working directory path",
                },
                "dir": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_dir: str, dir: str = ".") -> str:
    try:
        working_dir_abs_path = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(working_dir_abs_path,dir))
        valid_target_dir = os.path.commonpath([working_dir_abs_path, target_dir]) == working_dir_abs_path
        result_text = "current"
        if dir != ".":
            result_text = f"'{dir}'"
        result = f"Result for {result_text} directory:\n"
        if not valid_target_dir:
            result += f'    Error: Cannot list "{dir}" as it is outside the permitted working directory\n'
        elif not os.path.isdir(target_dir):
            result += f'    Error: "{dir}" is not a directory\n'
        else:
            for item in os.listdir(target_dir):
                target_dir_item_path = os.path.normpath(os.path.join(target_dir,item))
                file_size = os.path.getsize(target_dir_item_path)
                is_dir = os.path.isdir(target_dir_item_path)
                result += f"  - {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
        return result

    except Exception as e:
        return f"Error: {e}"
