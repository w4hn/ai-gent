import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute_path: str = os.path.abspath(working_directory)
        absoulte_file_path: str = os.path.normpath(os.path.join(absolute_path, file_path))

        if os.path.commonpath([absolute_path, absoulte_file_path]) != absolute_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(absoulte_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(absoulte_file_path), exist_ok=True)

        with open(absoulte_file_path, "w") as f:
            f.write(content)

        return f'Succesfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes to a file in a specified Path relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to read from, relative to the working directory (default is the working directory itself)",
                },
                "content": {
                    "type": "string",
                    "description": "Content that should be written into the file.",
                },
            },
            "required": ["file_path", "content"]
        },
    },
}
