import streamlit as st

from src.classifier import classify_persona
from src.rag_pipeline import RAGPipeline
from src.generator import generate_response

from src.escalator import (
    requires_escalation,
    build_handoff
)

st.set_page_config(
    page_title="Persona Support Agent"
)

st.title(
    "Persona Adaptive Support Agent"
)

rag = RAGPipeline()

query = st.chat_input(
    "Ask a support question..."
)

if query:

    persona_result = classify_persona(query)

    persona = persona_result["persona"]

    chunks = rag.retrieve(query)

    st.write(
        f"Detected Persona: {persona}"
    )

    if requires_escalation(
        query,
        chunks
    ):

        handoff = build_handoff(
            query,
            persona,
            chunks
        )

        st.error(
            "Escalated to Human Agent"
        )

        st.code(
            handoff,
            language="json"
        )

    else:

        response = generate_response(
            query,
            persona,
            chunks
        )

        st.success(response)