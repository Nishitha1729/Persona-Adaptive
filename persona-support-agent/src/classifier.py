import json
from google import genai
from google.genai import types
from src.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def classify_persona(message: str):

    schema = {
        "type": "OBJECT",
        "properties": {
            "persona": {
                "type": "STRING",
                "enum": [
                    "Technical Expert",
                    "Frustrated User",
                    "Business Executive"
                ]
            },
            "confidence": {"type": "NUMBER"},
            "reasoning": {"type": "STRING"}
        },
        "required": ["persona", "confidence", "reasoning"]
    }

    prompt = """
    Classify the customer into exactly one category:

    1. Technical Expert
    2. Frustrated User
    3. Business Executive

    Return JSON only.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=prompt,
            response_schema=schema,
            response_mime_type="application/json",
            temperature=0
        )
    )

    return json.loads(response.text)