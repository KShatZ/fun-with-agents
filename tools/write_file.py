from pathlib import Path

from pydantic import BaseModel, Field

from tools import ToolDefinition, ToolExecutionError


def write_file(path: str, content: str):

    file = Path(path).expanduser()
    if file.is_dir():
        raise ToolExecutionError(f"{path} is a directory.")

    try:
        # If files parent directories don't exist create them 
        file.parent.mkdir(parents=True, exist_ok=True)
        
        file.write_text(content, encoding="utf-8")
        return f"{len(content)} chars written to {path}"
    except Exception as e:
        raise ToolExecutionError(f"Error when writing to {path}: {e}")

class WriteFileInput(BaseModel):
    path: str = Field(description="The local file path to write changes too.")

WriteFile = ToolDefinition(
    name="write_file",
    description=(
        "Creates a new file at the given local path with the content provided written to it. "
        "If the parent directories in the path do not exist they will be created before the "
        "write occurs. Do not use this tool to edit already existing files, there is an edit_file "
        "tool for that. This tool is only to create new files."
        "Do not use to edit files, this is for new files only."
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
