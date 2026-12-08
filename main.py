from anthropic import Anthropic

from agent import Agent
from config import config
from tools import ReadFile

TOOLS = [
    ReadFile,
]

def get_user_input() -> str | None:
    try:
        user_input = input(config.user_input_prefix)
        return user_input
    except (EOFError, KeyboardInterrupt): # Ctrl+D, Ctrl+C
        print(f"\n{config.exit_message}")
        return None
    except Exception as e:
        # TODO: Come back to this, might want to return something else
        print(f"There was an error while capturing your input. Error: {e}")
        return None


def main():
    client = Anthropic(api_key=config.anthropic_api_key)
    agent = Agent(client=client, get_input=get_user_input, tools=TOOLS)
    agent.run()

if __name__ == "__main__":
    main()