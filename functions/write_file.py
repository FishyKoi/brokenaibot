import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)
        abs_working = os.path.abspath(working_directory)

        if os.path.commonpath([abs_working, abs_path]) != abs_working:
            return f'Error: Cannot write to "{file_path}" outside working directory'

        os.makedirs(os.path.dirname(abs_path), exist_ok=True)
        with open(abs_path, "w", encoding="utf-8") as f:
            f.write(content)

        return f'Successfully wrote "{file_path}" ({len(content)} chars)'
    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={"file_path": types.Schema(type=types.Type.STRING),
                    "content": types.Schema(type=types.Type.STRING)},
    ),
)
