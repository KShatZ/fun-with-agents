from pydantic import BaseModel, Field

class ToolResult(BaseModel):
    type: str = Field(default="tool_result", frozen=True)
    tool_use_id: str = None
    content: str | dict = None
    is_error: bool = False