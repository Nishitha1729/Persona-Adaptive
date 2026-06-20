from google import genai

from src.config import (
    GEMINI_API_KEY,
    GENERATION_MODEL
)

client = genai.Client(
    api_key=GEMINI_API_KEY
)

def get_persona_prompt(persona):

    if persona == "Technical Expert":
        return """
        Explain technically.
        Include logs, APIs,
        architecture details,
        diagnostics and root cause.
        """

    elif persona == "Frustrated User":
        return """
        Be empathetic.
        Use bullet points.
        Keep instructions simple.
        """

    return """
    Be concise.
    Focus on business impact,
    timelines and outcomes.
    """

def generate_response(
    query,
    persona,
    context_chunks
):

    context = "\n\n".join(
        [
            f"[{c['source']}] {c['text']}"
            for c in context_chunks
        ]
    )

    system_prompt = f"""
    {get_persona_prompt(persona)}

    Use ONLY the supplied context.

    CONTEXT:
    {context}
    """

    response = client.models.generate_content(
        model=GENERATION_MODEL,
        contents=query,
        config={
            "system_instruction":
                system_prompt,
            "temperature": 0.2
        }
    )

    return response.text