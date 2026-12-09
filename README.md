# Fun With Agents
This repo is meant to be a playground to play around with creating my own agent, tools, and learn
more about LLM's. 

## AI Notes

#### Token
A unit of text that the LLM processes

    1 token roughly 4 characters while 100 tokens roughly 75 words

#### Inference
A model using it's knowledge from **training** to generate some output.
- Image classifier inference is prediciting what the image is
- LLM doing inference is generating text

## Tools

> This section was created by the agent while testing out the file tools.

The agent has access to the following tools, defined in the `tools/` directory:

| Tool | Description | Parameters |
|------|-------------|------------|
| `read_file` | Reads and returns the contents of a local text file. Binary or very large files should not be read. | `path` (str): path to the file |
| `list_files` | Lists the directories, files, and misc items in a local directory, similar to `ls`. | `path` (str): path to the directory |
| `write_file` | Creates a new file with the given content, creating parent directories if needed. Only for new files. | `path` (str): path of the file to create; `content` (str): content to write |
| `edit_file` | Replaces the first occurrence of a string in an existing file. Does not create files. | `path` (str): path to the file; `old_str` (str): text to find; `new_str` (str): replacement text |
    


    
