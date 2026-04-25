from langchain.tools import tool

# TOOL 1: Extract
@tool
def extract_interaction(text: str) -> dict:
    """Extract structured interaction data from user input"""
    return {"action": "extract", "input": text}


# TOOL 2: Edit
@tool
def edit_interaction(text: str) -> dict:
    """Edit existing interaction fields based on correction"""
    return {"action": "edit", "input": text}


# TOOL 3: Clear
@tool
def clear_form(_: str = "") -> dict:
    """Clear the form completely"""
    return {"action": "clear"}


# TOOL 4: Save
@tool
def save_interaction(data: str) -> dict:
    """Save interaction to database"""
    return {"action": "save", "input": data}


# TOOL 5: Suggest
@tool
def suggest_summary(text: str) -> dict:
    """Generate improved summary"""
    return {"action": "suggest", "input": text}