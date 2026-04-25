from langchain_groq import ChatGroq
import json
import re

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key="Insert your groq API key here!"
)


def extract_data(text: str):
    prompt = f"""
Extract structured information from the text below.

Text:
{text}

Return ONLY valid JSON (no explanation, no backticks):

{{
  "doctor_name": "",
  "summary": "",
  "sentiment": "",
  "brochure_shared": ""
}}

Rules:
- doctor_name must start with "Dr" and be followed by a captalized name (e.g. Dr Smith)
- summary = short sentence of discussion
- sentiment = positive or negative
- brochure_shared = yes or no (infer if not mentioned)
- summary MUST be based ONLY on the given input, do not hallucinate
"""

    response = llm.invoke(prompt)

    raw = response.content.strip()

    print("RAW LLM:", raw)   # 🔍 debug (important)

    try:
        # 🔥 Remove markdown if LLM adds ```json
        cleaned = re.sub(r"```json|```", "", raw).strip()

        data = json.loads(cleaned)

        # ✅ Ensure ALL keys exist (prevents missing fields)
        return {
            "doctor_name": data.get("doctor_name", ""),
            "summary": data.get("summary", "Discussion with doctor"),
            "sentiment": data.get("sentiment", "positive"),
            "brochure_shared": data.get("brochure_shared", "no")
        }

    except Exception as e:
        print("ERROR PARSING:", e)

        # 💥 FALLBACK (this guarantees UI never breaks)
        return {
            "doctor_name": "Dr Unknown",
            "summary": "Discussion recorded",
            "sentiment": "positive",
            "brochure_shared": "no"
        }