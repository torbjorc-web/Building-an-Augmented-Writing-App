from openai import OpenAI
import streamlit as st
from tools.handler import get_completion_with_tools
import json

st.title("Training Manual Creator")

client = OpenAI()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "tool_calls" not in st.session_state:
    st.session_state.tool_calls = {}

for i, message in enumerate(st.session_state.messages):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if i in st.session_state.tool_calls:
            tool_call_info = st.session_state.tool_calls[i]
            st.info(f"""
🔧 **Tool Executed:** `{tool_call_info['function_name']}`

**Input:**
```json
{json.dumps(tool_call_info['function_args'], indent=2)}
```

**Output:**
```json
{json.dumps(tool_call_info['result'], indent=2)}
```
""")

if prompt := st.chat_input("Help me create training documentation..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            assistant_reply, updated_messages, tool_call_info = get_completion_with_tools(
                client=client,
                messages=st.session_state.messages
            )

            if tool_call_info:
                st.info(f"""
🔧 **Tool Executed:** `{tool_call_info['function_name']}`

**Input:**
```json
{json.dumps(tool_call_info['function_args'], indent=2)}
```

**Output:**
```json
{json.dumps(tool_call_info['result'], indent=2)}
```
""")

            st.markdown(assistant_reply)

            filtered_messages = []
            for msg in updated_messages:
                if msg["role"] == "user":
                    filtered_messages.append(msg)
                elif msg["role"] == "assistant" and not msg.get("tool_calls"):
                    filtered_messages.append(msg)

            st.session_state.messages = filtered_messages

            if tool_call_info:
                for idx in range(len(st.session_state.messages) - 1, -1, -1):
                    if st.session_state.messages[idx]["role"] == "assistant":
                        st.session_state.tool_calls[idx] = tool_call_info
                        break

        except Exception as e:
            st.error(f"Error: {str(e)}")
            if hasattr(e, 'response'):
                st.write("Response details:", e.response)