from pathlib import Path

from pydantic import BaseModel, Field

from tools import ToolDefinition, ToolExecutionError


def read_file(path: str) -> str:
    """A tool that reads a file at the given path on the system.

    :param path: Path to file on the system
    :type path: str
    :raises ValueError: Raised when the provided path does not exist or is not a file path
    :raises Exception: Raised when any other error is encountered while attempting to read
    the file at the given path.
    :return: The contents of the file, as returned by pathlibs read_text function.
    :rtype: str
    """

    file = Path(path).expanduser()
    if not file.is_file():
        raise ToolExecutionError(f"The provided path '{path}' either does not exist or is not a file.")
    
    try:
        return file.read_text(encoding="utf-8")
    except Exception as e:
        raise ToolExecutionError(f"Error reading file at path {path}: {e}")
   

class ReadFileInput(BaseModel):
    path: str = Field(description="The local file path of the file to read the contents of.")
    
ReadFile = ToolDefinition(
    name="read_file",
    description=(
        "Reads and returns the contents of a local file path. "
        "Works only on files such as text, code, config, documents, etc... "
        "Large files, binaries, or files that don't really have human readable "
        "text should not be read. Use this tool when you need to examine file contents "
        "to give an answer or process file contents in order to fulfill a user request. "
    ),
    input_schema=ReadFileInput.model_json_schema(),
    input_examples=[
        {"path": "~/Documents/monthly_planner.xls"},
        {"path": "~/Desktop/data_123.csv"},
        {"path": "~/Desktop/someTextFile.txt"}
    ],
    function=read_file
)
