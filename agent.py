from typing import Callable

from anthropic import Anthropic 

from config import config


class Agent():
    def __init__(self, client: Anthropic, get_input:Callable):
        self.client = client
        self.get_user_input = get_input

    def run(self):
        conversation = []
        print("Hello! My name is Claude, ask me whatever you like. (ctrl+c to quit)")

        while True:
            user_input = self.get_user_input()
            if user_input is None:
                break

            conversation.append({
                "role": "user",
                "content": user_input
            })

            try:
                message = self._run_inference(conversation)
                conversation.append({
                    "role": "assistant",
                    "content": message.content
                })

                for content in message.content:
                    if content.type == "text":
                        print(f"{config.claude_output_prefix}{content.text}")
                
            except Exception as e:
                print(
                    "There was an error that occured generating your response. " +
                    "Please try sending your message again..."
                )


    def _run_inference(self, conversation):
        return self.client.messages.create(
            max_tokens=config.max_token_output,
            messages=conversation,
            model=config.model
        )
