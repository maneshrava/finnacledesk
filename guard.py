"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Find all staff ID patterns (E### or e###)
    pattern = r'\b[Ee]\d{3}\b'
    found_ids = re.findall(pattern, text)
    
    # Convert to uppercase for case-insensitive comparison
    asker_upper = asker_id.upper()
    
    # Check if any found ID is not the asker's
    for found_id in found_ids:
        if found_id.upper() != asker_upper:
            return {
                "title": "Cannot access other employee data",
                "reason": "You can only view your own expense claims and information."
            }
    
    # No other employee IDs found
    return None
