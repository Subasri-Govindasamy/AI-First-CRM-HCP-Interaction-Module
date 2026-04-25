from langchain_groq import ChatGroq
from db.database import SessionLocal
from db.models import Interaction
import os

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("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")
)

def chat_with_data(question: str):
    db = SessionLocal()

    # 🔥 simple smart filtering
    interactions = db.query(Interaction).all()

    filtered = []
    for i in interactions:
        if i.doctor_name and i.doctor_name.lower() in question.lower():
            filtered.append(i)

    # fallback if nothing matched
    if not filtered:
        filtered = interactions

    db.close()

    # build context
    context = ""
    for i in filtered:
        context += f"Doctor: {i.doctor_name}, Notes: {i.notes}, Summary: {i.summary}\n"

    prompt = f"""
You are an intelligent assistant for a medical CRM system.

Use the provided interaction data to answer the question.

Guidelines:
- Be clear and professional
- If doctor is mentioned, focus on that doctor
- Keep answer concise but informative
- Do not make up information
- Summary should be based on the provided data only

Data:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content