import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_path: str = os.path.abspath(working_directory)
        target_dir: str = os.path.normpath(os.path.join(absolute_path, directory))

        if os.path.commonpath([absolute_path, target_dir]) != absolute_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        return get_directory_content(target_dir)
    except Exception as e:
        return f"Error: {e}"


def get_directory_content(directory_path: str) -> str:
    entrys: list[str] = os.listdir(directory_path)
    data: list[str] = []
    for entry in entrys:
        path: str = os.path.join(directory_path, entry)
        data.append(f"- {entry}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}")

    return "\n".join(data)


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
