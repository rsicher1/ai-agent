import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python file",
        "parameters": {
            "type": "object",
            "properties": {
                "working_dir": {
                    "type": "string",
                    "description": "Working directory path",
                },
                "file_path": {
                    "type": "string",
                    "description": "Path of python file to run",
                },
                "args": {
                    "type": "array",
                    "items": "string",
                    "description": "Arguments to pass to python with the file when the python command is run",
                },
            },
        },
    },
}

def run_python_file(
    working_dir: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        working_dir_abs_path = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(working_dir_abs_path,file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs_path, target_dir]) == working_dir_abs_path
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        valid_file = os.path.isfile(target_dir)
        if not valid_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command,
            cwd=working_dir_abs_path,
            capture_output=True,
            text=True, timeout=30,check=False)

        returncode = completed_process.returncode
        stdout = completed_process.stdout
        stderr = completed_process.stderr
        result = ""
        if returncode:
            result += f"Process exited with code {returncode}\n"
        if not stdout and not stderr:
            result += "No output produced\n"
        if stdout:
            result += f"STDOUT: {stdout}\n"
        if stderr:
            result += f"STDERR: {stderr}\n"

        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"
