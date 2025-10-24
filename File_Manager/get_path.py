from pathlib import Path

def get_path(*path_parts):
    """
    Get a path relative to the project root directory.

    Usage:
        get_path("dist", "item_comp.json")
        get_path("manager", "components", "data.txt")

    Returns the absolute path to the file/directory as a string.
    """
    current = Path(__file__).parent
    while current != current.parent:
        if (current / "main.py").exists() or (current / ".git").exists():
            project_root = current
            break
        current = current.parent
    else: project_root = Path(__file__).parent

    return str(project_root / Path(*path_parts))