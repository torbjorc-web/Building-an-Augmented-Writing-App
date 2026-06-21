# Training Manual Creator

An augmented writing assistant built with Streamlit and OpenAI tool calling. This app helps maintain an employee handbook by reading, writing, revising, deleting, and looking up handbook-related information.

## Features

- Read existing handbook sections.
- Create new handbook sections.
- Revise existing handbook sections.
- Delete handbook sections.
- Look up employee or role information from a JSON team directory.
- Display tool calls and tool results in the chat interface.

## Project Structure

A modular Python project is easier to understand, test, and extend when related code is grouped into packages and responsibilities are separated clearly [web:93][web:118].

- `main.py` - Streamlit chat UI.
- `tools/handler.py` - Tool orchestration and OpenAI response handling.
- `tools/read_section.py` - Reads a handbook section from the `content` folder.
- `tools/write_section.py` - Writes or revises a handbook section.
- `tools/delete_section.py` - Deletes a handbook section.
- `tools/lookup_contact.py` - Looks up people or roles in `team_directory.json`.
- `content/` - Stores handbook section files and the team directory JSON.

## Setup

1. Install dependencies:

```bash
pip install openai streamlit
```

2. Make sure your OpenAI API key is set:

```bash
export OPENAI_API_KEY="your-api-key"
```

3. Run the app:

```bash
streamlit run main.py
```

## How It Works

The app sends user prompts to the model along with a list of available tools. If the model decides a tool is needed, the app executes the tool locally and then sends the result back to the model for a final response [web:48][web:50]. Tool results are displayed in the chat interface so the user can see what happened.

## Example Usage

- “Describe to me the tools you have access to.”
- “Read `section_1` of the employee handbook and summarize it.”
- “Write a new `section_3` that says ‘Hello, world.’”
- “Look up Sarah Chen’s role at the company.”
- “Revise `section_3` so it describes Sarah Chen’s role at the company.”
- “Delete `section_3`.”

## Troubleshooting

### The app does not start
- Make sure all dependencies are installed.
- Check that you are running the app with:

```bash
streamlit run main.py
```

- Confirm that `main.py` is in the correct project root.

### OpenAI API key error
- Make sure your `OPENAI_API_KEY` is set correctly.
- If you are using Streamlit secrets, add the key to `.streamlit/secrets.toml`.
- Do not commit your secret key to GitHub.

### Tool call is not working
- Confirm that the tools are imported correctly in `tools/handler.py`.
- Make sure the `TOOLS` list includes every tool definition.
- Check that `client.chat.completions.create()` includes the `tools=TOOLS` parameter.

### File not found errors
- Make sure the `content/` folder exists.
- Confirm that section files are named correctly, such as `section_1.txt`.
- Make sure `team_directory.json` is inside the `content/` folder.

### Contact lookup returns not found
- Check that the name or role exists in `team_directory.json`.
- Try the exact person or role name used in the file.
- The lookup is case-insensitive, but spelling still matters.

## Notes

- Python function names should follow `snake_case`, which is already used in this project [web:71][web:74].
- `os.path.join()` is the standard way to build file paths in Python [web:72][web:81].
- `st.session_state` is used to preserve chat history across reruns in Streamlit [web:83].

## License

