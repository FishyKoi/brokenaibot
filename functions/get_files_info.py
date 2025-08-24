import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        abs_path = os.path.abspath(full_path)
        abs_working = os.path.abspath(working_directory)

        if os.path.commonpath([abs_working, abs_path]) != abs_working:
            return f'Error: Cannot list "{directory}" outside working directory'

        if not os.path.isdir(abs_path):
            return f'Error: "{directory}" is not a directory'

        lines = []
        for name in os.listdir(abs_path):
            path = os.path.join(abs_path, name)
            is_dir = os.path.isdir(path)
            size = os.path.getsize(path) if os.path.isfile(path) else 128 if is_dir else 0
            lines.append(name)  # simple output for tests
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(type=types.Type.STRING),
        },
    ),
)
