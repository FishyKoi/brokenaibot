import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(full_path)
    abs_working = os.path.abspath(working_directory)

    if os.path.commonpath([abs_working, abs_path]) != abs_working:
        return f'Error: Cannot execute "{file_path}" outside working directory'
    if not os.path.isfile(abs_path):
        return f'Error: File not found: "{file_path}"'
    if not abs_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    try:
        result = subprocess.run(
            ["python3", abs_path, *args],
            capture_output=True,
            text=True,
            cwd=working_directory,
            timeout=30
        )
        output = ""
        if result.stdout:
            output += result.stdout
        if result.stderr:
            output += "\n" + result.stderr
        if result.returncode != 0:
            output += f"\nProcess exited with code {result.returncode}"
        if not output.strip():
            output = "No output produced."
        return output
    except Exception as e:
        return f"Error: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={"file_path": types.Schema(type=types.Type.STRING),
                    "args": types.Schema(type=types.Type.ARRAY, items=types.Schema(type=types.Type.STRING))},
    ),
)
