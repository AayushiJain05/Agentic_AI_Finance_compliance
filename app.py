import streamlit as st
from agents.validation_agent import validate
from agents.compliance_agent import compliance_reasoning
from agents.memory_agent import RiskMemory
from core.event_bus import EventBus
from core.guardrails import enforce_guardrails
from workflows.n8n_trigger import send_to_n8n
from core.logger import log_event


# Page Config

st.set_page_config(
    page_title="Agentic Finance Compliance Checker",
    page_icon="🏦",
    layout="wide"
)


# Custom Styling

st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
        }
        .stButton>button {
            background-color: #0066cc;
            color: white;
            border-radius: 10px;
            height: 3em;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #004c99;
        }
        .card {
            padding: 20px;
            border-radius: 12px;
            background-color: white;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)


# Initialize Memory & Event Bus

memory = RiskMemory()
event_bus = EventBus()
event_bus.subscribe("RISK_DETECTED", send_to_n8n)


# Title Section

st.title("🏦 Agentic Personal Finance Compliance Checker")
st.caption("AI-powered Risk Detection • Guardrails Enforced • Event-Driven Architecture")


# Sidebar

with st.sidebar:
    st.header("📊 System Architecture")
    st.write("• Validation Agent")
    st.write("• Compliance Agent")
    st.write("• Memory Agent (Stateful)")
    st.write("• Guardrails")
    st.write("• Event Bus")
    st.write("• n8n Trigger (Automation)")
    st.success("Agentic + Event Driven + Safe AI")


# Input Section (2 Columns)

col1, col2 = st.columns(2)

with col1:
    annual_income = st.number_input("💰 Annual Income", min_value=0)
    cash = st.number_input("💵 Cash Deposits", min_value=0)
    txn = st.number_input("💳 High Value Transactions", min_value=0)

with col2:
    tds = st.number_input("🧾 TDS Deducted", min_value=0)
    foreign = st.checkbox("🌍 Foreign Assets")
    itr = st.checkbox("📄 ITR Filed")

st.divider()


# Run Button

if st.button("🚀 Run Compliance Check"):

    data = {
        "annual_income": annual_income,
        "cash_deposits": cash,
        "foreign_assets": foreign,
        "high_value_transactions": txn,
        "tds_deducted": tds,
        "itr_filed": itr
    }

    validated = validate(data)

    if isinstance(validated, str):
        st.error(validated)

    else:
        try:
            risks, explanation = compliance_reasoning(validated)
            memory.store(risks)

            safe_output = enforce_guardrails(explanation)

            
            # Output Section
           
            st.subheader("📋 Compliance Report")

            if risks:
                st.error("🚨 Risk Level: HIGH")
            else:
                st.success("✅ Risk Level: LOW")

            st.markdown(f"""
                <div class="card">
                    {safe_output}
                </div>
            """, unsafe_allow_html=True)

            
            # Metrics Dashboard
           
            st.subheader("📈 Risk Summary")
            m1, m2, m3 = st.columns(3)

            m1.metric("Total Risks Detected", len(risks))
            m2.metric("Foreign Assets", "Yes" if foreign else "No")
            m3.metric("ITR Filed", "Yes" if itr else "No")

           
            # Event Trigger
            
            if risks:
                event_bus.emit("RISK_DETECTED", {"risks": risks})
                log_event(str(risks))
                st.warning("⚠️ Risk Event Triggered → Sent to n8n Workflow")

            
            # Memory Section
           
            st.subheader("🧠 Risk History (Stateful Memory)")
            st.info(memory.get_history())

        except Exception as e:
            st.error("❌ System error occurred")
            log_event(str(e))