import os


def list_files(directory="."):
    """List all files in the given directory."""
    try:
        return os.listdir(directory)
    except Exception as e:
        print(f"Error listing files in directory '{directory}': {e}")
        return []


def read_raw_file(path):
    """Read the contents of a file."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except Exception as e:
        print(f"Error reading file '{path}': {e}")
        return None
