import os

def delete_section(section_number):
    """Deletes a training manual section file from the content folder."""
    try:
        file_path = os.path.join(os.path.dirname(__file__), "..", "content", f"section_{section_number}.txt")

        if not os.path.exists(file_path):
            return {"status": "error", "message": f"Training section {section_number} not found"}

        os.remove(file_path)

        return {
            "status": "success",
            "message": f"Training section {section_number} deleted successfully",
            "filename": f"section_{section_number}.txt"
        }

    except Exception as e:
        return {"status": "error", "message": f"Failed to delete section: {str(e)}"}


delete_section_tool_definition = {
    "type": "function",
    "function": {
        "name": "delete_section",
        "description": "Deletes a section of the employee handbook. Only call this tool if the user is completely certain they want the file deleted. If it seems like the file should be deleted but the user has not clearly said so, ask for confirmation instead.",
        "parameters": {
            "type": "object",
            "properties": {
                "section_number": {
                    "type": "integer",
                    "description": "The section number to delete (e.g., 1, 2, 3)"
                }
            },
            "required": ["section_number"],
            "additionalProperties": False
        }
    },
    "strict": True
}