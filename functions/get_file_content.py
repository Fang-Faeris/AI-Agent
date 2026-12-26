import os

from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads text from a file within the working directory and returns its contents, which may be truncated at the configured character limit.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the file to read, such as 'main.py'.",
                },
            },
            "required": ["file_path"],
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    """Read a file within the allowed root, with a maximum character limit.

    Args:
        working_directory: Root directory this function may read from.
        file_path: Relative path of the file to read.

    Returns:
        File contents, possibly with a truncation notice, or an Error message.
    """
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_file_path]) != working_dir_abs:
            return (
                f'Error: Cannot read "{file_path}" as it is outside '
                "the permitted working directory"
            )
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r", encoding="utf-8") as f:
            file_content_string = f.read(MAX_CHARS)
            # One extra character distinguishes a truncated file from an exact fit.
            if f.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

        return file_content_string

    except Exception as e:
        return f'Error: reading file "{file_path}": {e}'
