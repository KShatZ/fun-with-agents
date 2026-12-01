from typing import Callable

from anthropic import Anthropic
from pydantic import BaseModel, ConfigDict

class Agent(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    client: Anthropic
    get_user_message: Callable

def create_agent(client: Anthropic, input_func: callable) -> Agent:
    return Agent(
        client=client,
        get_user_message=input_func
    )