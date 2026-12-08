from pathlib import Path
import json

from pydantic import BaseModel, Field

from tools import ToolDefinition, ToolExecutionError


def list_files(path: str) -> dict:
    """Agent tool that lists the contents of a directory given a local path.

    :param path: The local directory path to list the contents of.
    :type path: str
    :return: A JSON string with 'directories', 'files', and 'misc' keys, each containing ]
    a list of paths.
    :rtype: str
    """

    path = Path(path).expanduser()
    if not path.is_dir():
        raise ToolExecutionError(
            f"{path} is either inaccessible, missing, or not a directory."
        )

    files, dirs, misc = [], [], []
    try:
        for item in path.iterdir():
            if item.is_dir():
                dirs.append(str(item))
            elif item.is_file():
                files.append(str(item))
            else:
                misc.append(str(item))
    except Exception as e:
        raise ToolExecutionError(
            f"Error while getting directory structure at {path}: {e}"
        )

    return json.dumps({
        "directories": dirs,
        "files": files,
        "misc": misc
    })


class ListFilesInput(BaseModel):
    path: str = Field(
        description="A local directory path to the list the contents of."
    )

ListFiles = ToolDefinition(
    name="list_files",
    description=(
        "Given a local directory path, returns the contents as if the -ls bash command was used "
        "Returns the directories, files, and any misc items that don't fall under the other two "
        "categories. Use this tool if you need to view a directory, follows paths, etc..."
    ),
    input_schema=ListFilesInput.model_json_schema(),
    input_examples=[
        {"path": "~/Desktop"},
        {"path": "/etc/"},
        {"path": "~/Documents/notes/ai"}
    ],
    function=list_files
)