from pathlib import Path

from pydantic import BaseModel, Field

from tools import ToolDefinition, ToolExecutionError


# TODO: Edits:
#  - This tool should only create new files and have the ability to create a dir if need be
#  - No need to return the whole file back to the model
# - An edit file should be created when editing files - a find and replace string strat
def write_file(path: str, content: str):

    file = Path(path).expanduser()
    if file.is_dir():
        raise ToolExecutionError(f"{path} is a directory.")

    try:
        file.write_text(content, encoding="utf-8")
    except Exception as e:
        raise ToolExecutionError(f"Error when writing to {path}: {e}")

    try:
        return file.read_text(encoding="utf-8")
    except Exception as e:
        raise ToolExecutionError(f"Error reading the new write to {path}: {e}")


class WriteFileInput(BaseModel):
    path: str = Field(description="The local file path to write changes too.")

WriteFile = ToolDefinition(
    name="write_file",
    description=(
        "Writes content to a local file path. If the path points to a file that already exists, "
        "the tool overwrites the existing file with the new content. If the file is not present "
        "a new file is created at the specified path with the given content. Path must be a valid "
        "file type that can have text written to it, the tool does not write in byte mode "
        "Use this tool when you need to create a new file with existing content or update the "
        "contents of an existing file. The tool will return the contents of the file, after "
        "writing the new contents, closing the file, and opening it again. This can be used for "
        "validation of a correct write."
    ),
    input_schema=WriteFileInput.model_json_schema(),
    input_examples=[
        {
            "path": "~/Desktop/test.txt", 
            "content": "This is a test text file!\nFun with agents."},
        {
            "path": "~/Documents/coding_projects/agent/main.py",
            "content": "print('Hello World! I am an agent :)')"
        }
    ],
    function=write_file
)
