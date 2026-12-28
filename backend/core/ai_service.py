import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def parse_voice_to_quote(transcript: str) -> dict:
    prompt = f"""
    You are an Australian tradie quoting assistant.
    Convert the following voice note into a structured JSON quote.
    Return ONLY valid JSON with this exact structure:
    {{
        "title": "Short descriptive job title",
        "items": [
            {{
                "description": "Item or labor description",
                "item_type": "labor" or "material",
                "quantity": 1,
                "unit_price": 100.00
            }}
        ]
    }}
    Voice note: "{transcript}"
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.1,
    )

    return json.loads(response.choices[0].message.content)