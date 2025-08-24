import os
from google.genai import types

MAX_FILE_LENGTH = 10000

def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)
        abs_working = os.path.abspath(working_directory)

        if os.path.commonpath([abs_working, abs_path]) != abs_working:
            return f'Error: Cannot read "{file_path}" outside working directory'
        if not os.path.isfile(abs_path):
            return f'Error: File not found: "{file_path}"'

        with open(abs_path, "r", encoding="utf-8") as f:
            content = f.read()

        if len(content) > MAX_FILE_LENGTH:
            content = content[:MAX_FILE_LENGTH] + f' [...truncated]'
        return content
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file, truncated if too long.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={"file_path": types.Schema(type=types.Type.STRING)},
    ),
)
