from fastapi import FastAPI
from pydantic import BaseModel
from services.graph import app_graph
from fastapi.middleware.cors import CORSMiddleware
from db.database import SessionLocal
from db.models import Interaction

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow React (localhost:3000)
    allow_credentials=True,
    allow_methods=["*"],   # ✅ IMPORTANT (allows OPTIONS)
    allow_headers=["*"],
)

# Request model
class ChatRequest(BaseModel):
    message: str
    current_form: dict = {}

# Health check
@app.get("/health")
def health():
    return {"status": "ok"}

# 🧠 Chat endpoint (LangGraph)
@app.post("/chat")
def chat(data: dict):
    message = data.get("message", "")
    current_form = data.get("current_form", {})

    # ✅ Merge form state with new input
    state = {
        "input": message,
        "doctor_name": current_form.get("doctor_name", ""),
        "date": current_form.get("date", ""),
        "sentiment": current_form.get("sentiment", ""),
        "summary": current_form.get("summary", ""),
        "brochure_shared": current_form.get("brochure_shared", "")
    }

    print("STATE BEFORE:", state)  # debug

    result = app_graph.invoke(state)

    print("STATE AFTER:", result)  # debug

    print("SAVING DATA:", result)

    return {
        "form": result,
        "message": "Updated via AI"
    }

# 👇 ADD IT HERE (not inside chat function)
@app.get("/all")
def get_all():
    db = SessionLocal()
    data = db.query(Interaction).all()
    db.close()

    return data

# 💾 Save endpoint
@app.post("/save")
def save(data: dict):
    print("Saved:", data)
    return {"message": "saved to database"}