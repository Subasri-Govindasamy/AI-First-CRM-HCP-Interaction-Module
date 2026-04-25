from langgraph.graph import StateGraph
from typing import TypedDict
from services.llm import extract_data
from db.database import SessionLocal
from db.models import Interaction

class State(TypedDict, total=False):
    input: str
    doctor_name: str
    date: str
    sentiment: str
    summary: str
    brochure_shared: str


# ✅ TOOL 1: Extract interaction
def log_tool(state):
    data = extract_data(state["input"])

    return {
        "doctor_name": data.get("doctor_name") or state.get("doctor_name", ""),
        "summary": data.get("summary") or state.get("summary", ""),
        "sentiment": data.get("sentiment") or state.get("sentiment", "positive"),
        "brochure_shared": data.get("brochure_shared") or "no",
        "date": "today"
    }

# ✅ TOOL 2: Edit interaction
def edit_tool(state):
    text = state["input"].lower()
    updated = state.copy()

    # ✅ Sentiment (rule-based, not LLM)
    if "negative" in text:
        updated["sentiment"] = "negative"
    elif "positive" in text:
        updated["sentiment"] = "positive"

    # ✅ Brochure
    if "brochure" in text:
        if "no" in text:
            updated["brochure_shared"] = "no"
        elif "yes" in text:
            updated["brochure_shared"] = "yes"
        


    # ✅ Date
    if "yesterday" in text:
        updated["date"] = "yesterday"
    elif "today" in text:
        updated["date"] = "today"

    # ✅ Doctor name (SAFE replace only when explicitly said)
    if "dr" or "doctor" in text:
        words = text.split()
        for i, w in enumerate(words):
            if w == "dr" and i + 1 < len(words):
                updated["doctor_name"] = "Dr " + words[i+1].capitalize()

    return updated


# ✅ TOOL 3: Clear form
def clear_tool(state: State):
    return {
        "doctor_name": "",
        "date": "",
        "sentiment": "",
        "summary": "",
        "brochure_shared": ""
    }


# ✅ TOOL 4: Set date
def date_tool(state: State):
    text = state["input"].lower()
    if "yesterday" in text:
        return {"date": "yesterday"}
    if "today" in text:
        return {"date": "today"}
    return {}


# ✅ TOOL 5: Save trigger
def save_tool(state):
    db = SessionLocal()

    interaction = Interaction(
        doctor_name=state.get("doctor_name"),
        notes=state.get("summary"),
        summary=state.get("summary")
    )

    db.add(interaction)
    db.commit()
    db.close()

    return {
        **state,
        "status": "saved to database"
    }


# 🧠 Router
def router(state):
    text = state["input"].lower()

    # ✅ CLEAR
    if "clear" in text:
        return "clear"

    # ✅ DATE CHANGE (VERY IMPORTANT FIX)
    if "yesterday" in text or "today" in text:
        return "edit"

    # ✅ EDIT
    if any(word in text for word in ["change", "edit", "update"]):
        return "edit"

    # ✅ SAVE
    if any(word in text for word in ["save", "submit"]):
        return "save"

    # DEFAULT
    return "log"


# 🚀 Graph
graph = StateGraph(State)

graph.add_node("log", log_tool)
graph.add_node("edit", edit_tool)
graph.add_node("clear", clear_tool)
graph.add_node("date", date_tool)
graph.add_node("save", save_tool)

graph.set_conditional_entry_point(router)

app_graph = graph.compile()