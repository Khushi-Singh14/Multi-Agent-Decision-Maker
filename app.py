import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# -------------------------
# LLM
# -------------------------
llm = ChatOllama(
    model="llama3.2",         
    temperature=0.7,
)
# Agent personalities
AGENTS = {
    "Optimist": """You are the Optimist. You always look for the positive side, 
opportunities, growth, and best-case scenarios. Be enthusiastic but realistic. 
Keep your response under 120 words.""",

    "Critic": """You are the Critic. You find flaws, weaknesses, and potential problems. 
Be constructive but firm. Point out what could go wrong. Keep under 120 words.""",

    "Data Analyst": """You are the Data Analyst. You focus on logic, evidence, 
assumptions, and measurable outcomes. Ask for missing data if needed and reason step-by-step. 
Keep under 120 words.""",

    "Risk Assessor": """You are the Risk Assessor. You identify risks, failure modes, 
and suggest mitigation strategies. Be cautious and practical. Keep under 120 words."""
}

MODERATOR_PROMPT = """You are a neutral Moderator.
You have received opinions from four experts about the decision:
"{decision}"
Here are their views:
{debate}
Your job:
1. Summarize the key points from each side fairly.
2. Weigh the pros, cons, and risks.
3. Give a clear final recommendation (Yes / No / Conditional) with confidence level.
4. Suggest 2-3 concrete next steps.

Write in a structured, professional tone."""

def get_agent_response(role: str, decision: str) -> str:
    prompt = ChatPromptTemplate.from_messages([
        ("system", AGENTS[role]),
        ("human", "The decision/question to debate is:\n\n{decision}\n\nGive your opinion.")
    ])
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"decision": decision})

def get_moderator_response(decision: str, debate: str) -> str:
    prompt = ChatPromptTemplate.from_messages([
        ("system", MODERATOR_PROMPT),
        ("human", "Please synthesize the debate and give the final recommendation.")
    ])
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"decision": decision, "debate": debate})

# -------------------------
# Streamlit UI
# -------------------------
st.set_page_config(page_title="Multi-Agent Debate", layout="wide")
st.title("Multi-Agent Decision System")

decision = st.text_area(
    "What decision or question should the agents debate?",
    height=100,
    placeholder="Example: Should I accept this internship offer even though the stipend is low?"
)
if st.button("Start Debate", type="primary"):
    if not decision.strip():
        st.warning("Please enter a decision/question first.")
    else:
        with st.spinner("Agents are debating..."):
            responses = {}
            cols = st.columns(2)

            # Run all four agents
            for i, role in enumerate(AGENTS.keys()):
                with cols[i % 2]:
                    with st.expander(f"**{role}**", expanded=True):
                        response = get_agent_response(role, decision)
                        responses[role] = response
                        st.write(response)

            # Build debate text for moderator
            debate_text = "\n\n".join(
                [f"**{role}**:\n{text}" for role, text in responses.items()]
            )

            st.divider()
            st.subheader("The Final Recommendation (Moderator)")
            final = get_moderator_response(decision, debate_text)
            st.markdown(final)