from core.rules_engine import evaluate_rules

# Try modern LangChain imports
try:
    from langchain_core.prompts import PromptTemplate
    from langchain_community.llms import OpenAI

    _HAS_LANGCHAIN = True
except Exception:
    PromptTemplate = None
    OpenAI = None
    _HAS_LANGCHAIN = False


template = """
You are a financial compliance assistant.

Financial Data:
{data}

Rule Based Risks:
{rule_risks}

Explain clearly:
1. Why these risks are triggered
2. What compliance issue they represent
3. What action the user should take
"""


if _HAS_LANGCHAIN:
    prompt = PromptTemplate(
        input_variables=["data", "rule_risks"],
        template=template,
    )
else:
    prompt = None


def _simple_explanation(rule_risks):
    if not rule_risks:
        return "No compliance risks detected."

    lines = ["Detected compliance risks:"]
    for r in rule_risks:
        lines.append(f"- {r}")

    lines.append("")
    lines.append("Recommendation: Review and correct the flagged items.")

    return "\n".join(lines)


def compliance_reasoning(data):

    # 🔹 Step 1: Deterministic rule engine
    rule_risks = evaluate_rules(data)

    # 🔹 Step 2: If no LangChain, fallback safely
    if not _HAS_LANGCHAIN:
        return rule_risks, _simple_explanation(rule_risks)

    # 🔹 Step 3: If risks empty, return directly (no LLM needed)
    if not rule_risks:
        return rule_risks, "No compliance risks detected."

    try:
        llm = OpenAI(temperature=0)
        chain = prompt | llm

        explanation = chain.invoke({
            "data": str(data),
            "rule_risks": str(rule_risks)
        })

        return rule_risks, explanation

    except Exception:
        # Safe fallback
        return rule_risks, _simple_explanation(rule_risks)