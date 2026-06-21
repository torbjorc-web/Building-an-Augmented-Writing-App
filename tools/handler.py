import json
from .write_section import write_section, write_section_tool_definition
from .read_section import read_section, read_section_tool_definition
from .delete_section import delete_section, delete_section_tool_definition
from .lookup_contact import lookup_contact, lookup_contact_tool_definition

FUNCTION_REGISTRY = {
    "write_section": write_section,
    "read_section": read_section,
    "delete_section": delete_section,
    "lookup_contact": lookup_contact
}

TOOLS = [
    write_section_tool_definition,
    read_section_tool_definition,
    delete_section_tool_definition,
    lookup_contact_tool_definition
]

def process_tool_calls(response):
    message = response.choices[0].message

    if not hasattr(message, "tool_calls") or not message.tool_calls:
        return None

    tool_call = message.tool_calls[0]
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments)
    return {
        "id": tool_call.id,
        "function_name": function_name,
        "function_args": function_args
    }

def execute_function(function_name, function_args):
    if function_name in FUNCTION_REGISTRY:
        return FUNCTION_REGISTRY[function_name](**function_args)
    else:
        return {"error": f"Unknown function: {function_name}"}

def get_completion_with_tools(client, messages):
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages,
        tools=TOOLS
    )

    tool_call = process_tool_calls(response)
    tool_call_info = None

    if not tool_call:
        return response.choices[0].message.content, messages + [{"role": "assistant", "content": response.choices[0].message.content}], tool_call_info

    function_name = tool_call["function_name"]
    function_args = tool_call["function_args"]
    result = execute_function(function_name, function_args)

    tool_call_info = {
        "id": tool_call["id"],
        "function_name": function_name,
        "function_args": function_args,
        "result": result
    }

    updated_messages = messages.copy()

    assistant_message = response.choices[0].message
    updated_messages.append({
        "role": "assistant",
        "content": assistant_message.content,
        "tool_calls": [{
            "id": tool_call["id"],
            "type": "function",
            "function": {
                "name": function_name,
                "arguments": json.dumps(function_args)
            }
        }]
    })

    updated_messages.append({
        "role": "tool",
        "tool_call_id": tool_call["id"],
        "content": json.dumps(result)
    })

    final_response = client.chat.completions.create(
        model="gpt-4.1",
        messages=updated_messages
    )

    final_content = final_response.choices[0].message.content
    updated_messages.append({"role": "assistant", "content": final_content})

    return final_content, updated_messages, tool_call_info