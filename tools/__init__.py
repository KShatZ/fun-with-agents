# --- Model Definitions --- #
from .models.tool_definition import ToolDefinition
from .models.tool_result import ToolResult

# --- Custom Errors --- #
class ToolExecutionError(Exception):
    """Raised when a tool encounters an error during exectuion"""
    pass

# --- Tools --- #
from .read_file import ReadFile
from .list_files import ListFiles
from .write_file import WriteFile
from .edit_file import EditFile

ALL_TOOLS = [ReadFile, ListFiles, WriteFile, EditFile]