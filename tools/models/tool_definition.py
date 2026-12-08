from typing import Callable

from pydantic import BaseModel

# We could make this type more specific as well as break out input_schema into it's own type
class ToolDefinition(BaseModel):
    name: str
    description: str
    input_schema: dict
    input_examples: list | None = None
    function: Callable