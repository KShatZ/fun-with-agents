from typing import Callable

from anthropic import Anthropic

from config import config
from tools import ALL_TOOLS, ToolDefinition, ToolResult
    

class Agent():
    def __init__(self, client: Anthropic, get_input:Callable, tools: list[ToolDefinition] = None):
        self.client = client
        self.get_user_input = get_input

        if tools is None:
            tools = ALL_TOOLS  
        self.tools = [tool.model_dump(exclude=("function")) for tool in tools]
        self.tool_functions = {tool.name: tool.function for tool in tools}

    def run(self):
        conversation = []
        prompt_user = True
        
        print("Hello! My name is Claude, ask me whatever you like. (ctrl+c to quit)")
        while True:
            if prompt_user:
                user_input = self.get_user_input()
                if user_input is None:
                    break

                conversation.append({
                    "role": "user",
                    "content": user_input
                })

            try:
                # TODO: Handle if inference throws an error correctly
                message = self._run_inference(conversation)
                conversation.append({
                    "role": "assistant",
                    "content": message.content
                })

                tool_results = [] 
                for content in message.content:
                    if content.type == "text":
                        print(f"{config.claude_output_prefix}{content.text}")
                    if content.type == "tool_use":
                        tool_id = content.id
                        tool_name = content.name
                        params = content.input

                        tool_result = self._execute_tool(tool_id, tool_name, params)
                        tool_results.append(tool_result.model_dump())

                if not tool_results:
                    prompt_user = True
                    continue
                
                conversation.append({
                    "role": "user",
                    "content": tool_results
                })
                prompt_user = False

            except Exception as e:
                print(
                    "There was an error that occured generating your response. " +
                    "Please try sending your message again..."
                )
                print(f"\033[95mDEBUG:\033[0m {e}")


    def _run_inference(self, conversation: list[dict]):
        return self.client.messages.create(
            max_tokens=config.max_token_output,
            messages=conversation,
            model=config.model, 
            tools=self.tools
        )

    def _execute_tool(self, tool_id: str, tool_name: str, tool_params: dict) -> ToolResult:

        result = ToolResult(tool_use_id=tool_id)

        if tool_name not in self.tool_functions:
            result.is_error = True
            result.content = f"The tool '{tool_name}' does not exist."
        else:
            try:
                print(f"\033[93m Using tool '{tool_name}' with following params {tool_params.items()} \033[0m")
                result.content = self.tool_functions[tool_name](**tool_params)
            except Exception as e:
                result.is_error = True
                result.content = f"Tool '{tool_name}' execution error: {e}"

        return result