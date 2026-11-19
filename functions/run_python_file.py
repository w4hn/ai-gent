import os
import subprocess


def run_python_file(
        working_directory: str, file_path: str, args: list[str] | None = None
        ) -> str:
    try:
        absolute_path: str = os.path.abspath(working_directory)
        absoulte_file_path: str = os.path.normpath(os.path.join(absolute_path, file_path))

        if os.path.commonpath([absolute_path, absoulte_file_path]) != absolute_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(absoulte_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not absoulte_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", absoulte_file_path]

        if args:
            command.extend(args)

        completed_process = subprocess.run(
                command,
                cwd=absolute_path,
                capture_output=True,
                text=True,
                timeout=30
        )

        output: list[str] = []

        if completed_process.returncode != 0:
            output.append(f"Process exited with code {completed_process.check_returncode}")

        if not completed_process.stderr and not completed_process.stdout:
            output.append("No output produced")

        if completed_process.stdout:
            output.append(f'STDOUT:\n{completed_process.stdout}')
        if completed_process.stderr:
            output.append(f'STDERR:\n{completed_process.stderr}')
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run's the python file at the named path realtive to the working directory with optional arguments.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to run, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "An array of arguments for the python file to run. If not defined it will be set to None.",
                },
            },
            "required": ["file_path"]
        },
    },
}
