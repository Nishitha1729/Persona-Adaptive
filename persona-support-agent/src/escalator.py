import json

SENSITIVE_KEYWORDS = [
    "refund",
    "billing",
    "charge",
    "payment",
    "lawsuit",
    "legal",
    "account deletion"
]

def requires_escalation(
    query,
    context_chunks,
    threshold=0.45
):

    if not context_chunks:
        return True

    best_score = max(
        c["score"]
        for c in context_chunks
    )

    if best_score < threshold:
        return True

    lower_query = query.lower()

    if any(
        word in lower_query
        for word in SENSITIVE_KEYWORDS
    ):
        return True

    return False


def build_handoff(
    query,
    persona,
    chunks
):

    return json.dumps(
        {
            "persona": persona,
            "customer_issue": query,
            "retrieved_sources":
                [c["source"] for c in chunks],
            "confidence":
                max([c["score"] for c in chunks])
                if chunks else 0,
            "recommended_action":
                "Human review required."
        },
        indent=2
    )