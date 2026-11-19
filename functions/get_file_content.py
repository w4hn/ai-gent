import os
from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute_path: str = os.path.abspath(working_directory)
        absoulte_file_path: str = os.path.normpath(os.path.join(absolute_path, file_path))

        if os.path.commonpath([absolute_path, absoulte_file_path]) != absolute_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(absoulte_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(absoulte_file_path, "r") as f:
            content: str = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[... File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Gets the content of a file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to read from, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"],
        },
    },
}
