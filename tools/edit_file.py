from pathlib import Path

from pydantic import BaseModel, Field

from tools import ToolDefinition, ToolExecutionError

def edit_file(path: str, old_str: str, new_str: str) -> str:
    """Edits the file at the provided path by replacing an existing string within the file with
    a new string. Replaces just the first occurence.

    :param path: The local path of file to edit
    :type path: str
    :param old_str: String to find and replace in the provided file.
    :type old_str: str
    :param new_str: String to replace old_str with.
    :type new_str: str
    :raises ToolExecutionError: _description_
    :raises ToolExecutionError: _description_
    :raises ToolExecutionError: _description_
    :raises ToolExecutionError: _description_
    :return: Success message
    :rtype: str
    """

    if old_str == new_str:
        raise ToolExecutionError("old_str and new_str must be different.")
    
    file = Path(path).expanduser()
    try:
        contents = file.read_text(encoding="utf-8")
        if contents.count(old_str) == 0:
            raise ToolExecutionError(f"{old_str} does not exist in the file {path}")

        file.write_text(contents.replace(old_str, new_str, 1))
        return f"Removed {len(old_str)} chars and wrote {len(new_str)} chars in {path}"
    except FileNotFoundError:
        raise ToolExecutionError(f"{path} does not exist. Use write_file tool.")
    except Exception as e:
        raise ToolExecutionError(f"Error editing {path}: {e}")


class EditFileInput(BaseModel):
    path: str = Field(description="Local path of the file to edit")
    old_str: str = Field(description="The string to find and overwrite in the file.")
    new_str: str = Field(description="The string to overwrite the old string with in the file.")

EditFile = ToolDefinition(
    name="edit_file",
    description=(
        "Edits an already existing file at the provided path by finding the provided string "
        "to replace and overwrites it with the new string. Only the first occurence of the old "
        "string is replaced. Does not create directories or new files, use the write_tool instead."
    ),
    input_schema=EditFileInput.model_json_schema(),
    input_examples=[
        {
            "path": "~/Desktop/dev/some_project/hello_world.py",
            "old_str": "print('Hello World!')",
            "new_str": "print('Hello Claude!')"
        }
    ],
    function=edit_file
)