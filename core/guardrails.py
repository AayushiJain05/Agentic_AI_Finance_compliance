def enforce_guardrails(text):

    banned = ["avoid tax", "guaranteed approval"]

    for word in banned:
        if word in text.lower():
            return "⚠️ Unsafe advice blocked."

    return text