import os
import time
from pathlib import Path
import subprocess
import shlex

def find_filepath(name: str, root=None) -> Path | None:
    """
    Traverses the files in the project directory and subdirectories. 
    Returns the filepath of the file whose name matches the argument. 
    If corresponding file does not exist, or if the extension is .py then 
    return null. 

    Parameters:
        name (str): name of file (case sensitive)
        root (str): project directory
    """
    if root is None:
        root = Path.cwd()
    else:
        root = Path(root)

    for file in root.rglob("*"):
        if file.is_file() and file.name == name:
            if file.suffix == ".py":
                continue
            return file

    return None
   

def get_file_timestamp(file: Path) -> float: 
    """
    Retrieves last-modified timestamp of a file

    Parameters:
        file (Path): the file's Path object

    Returns:
        float: timestamp (last modified) formatted in seconds since the Unix Epoch
    """
    return file.stat().st_mtime # Use strftime() method to convert to date and time instead of seconds since the Unix epoch


def pass_to_terminal(recipe: str):
    print(recipe)
    
    if not recipe or not recipe.strip():
        print("error with command")
        return -1
    
    args = shlex.split(recipe)
    print(args)
    return subprocess.run(args, shell=False).returncode

