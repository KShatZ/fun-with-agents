from typing import Callable

from anthropic import Anthropic
from pydantic import BaseModel, ConfigDict


class Agent():

    def __init__(self, client: Anthropic, get_input:Callable):
        self.client = client
        self.get_user_input = get_input

    def run():
        pass
