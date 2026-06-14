"""
app.py — GenAI Coding Assistant
Deployable on Streamlit Cloud & Hugging Face Spaces.
Uses HuggingFace Inference API (CodeLlama) — no local Ollama needed.
"""

import os
import streamlit as st
from huggingface_hub import InferenceClient

# ──────────────────────────────────────────────────────────────
# Page config
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CodeLlama Assistant",
    page_icon="🦙",
    layout="wide",
)

# ──────────────────────────────────────────────────────────────
# HuggingFace Inference API setup
# Set HF_TOKEN in Streamlit Cloud Secrets or HF Spaces Secrets
# ──────────────────────────────────────────────────────────────
HF_TOKEN = os.environ.get("HF_TOKEN", "")
MODEL_ID  = "codellama/CodeLlama-7b-Instruct-hf"

@st.cache_resource
def get_client():
    return InferenceClient(token=HF_TOKEN if HF_TOKEN else None)

client = get_client()

# ──────────────────────────────────────────────────────────────
# Prompt templates
# ──────────────────────────────────────────────────────────────
PROMPT_TEMPLATES = {
    "Generate Code": (
        "[INST] You are an expert Python developer.\n"
        "Generate clean, well-commented Python code for the following request.\n"
        "Return ONLY the code block.\n\n"
        "Request: {user_input} [/INST]"
    ),
    "Explain Code": (
        "[INST] You are a senior software engineer.\n"
        "Explain the following Python code step by step.\n"
        "Cover: purpose, logic flow, inputs/outputs.\n\n"
        "Code:\n```python\n{user_input}\n``` [/INST]"
    ),
    "Debug Code": (
        "[INST] You are an expert Python debugger.\n"
        "Find ALL bugs in the code below. For each bug:\n"
        "1. State the location\n"
        "2. Explain the problem\n"
        "3. Show the fix\n"
        "Then provide the fully corrected code.\n\n"
        "Buggy Code:\n```python\n{user_input}\n``` [/INST]"
    ),
    "Optimize Code": (
        "[INST] You are a Python performance expert.\n"
        "Optimize the following code for:\n"
        "- Time/space complexity\n"
        "- Pythonic style\n"
        "- Readability\n\n"
        "Show the optimized version with comments.\n\n"
        "Original Code:\n```python\n{user_input}\n``` [/INST]"
    ),
}

def build_prompt(task: str, user_input: str) -> str:
    template = PROMPT_TEMPLATES.get(task, "{user_input}")
    return template.format(user_input=user_input.strip())

def call_model(prompt: str, max_new_tokens: int = 512) -> str:
    try:
        response = client.text_generation(
            prompt,
            model=MODEL_ID,
            max_new_tokens=max_new_tokens,
            temperature=0.2,
            do_sample=True,
        )
        return response
    except Exception as e:
        return f"API Error: {e}\n\nMake sure HF_TOKEN is set in Secrets."

# ──────────────────────────────────────────────────────────────
# Sidebar
# ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("Settings")
    if HF_TOKEN:
        st.success("HF Token detected")
    else:
        st.warning("No HF_TOKEN found.\nAdd it in Settings > Secrets:\nHF_TOKEN = 'hf_...'")

    max_tokens = st.slider("Max output tokens", 128, 1024, 512, 64)
    st.markdown("---")
    st.markdown("### Task Guide")
    st.markdown(
        "- **Generate** — describe what to build\n"
        "- **Explain** — paste code to understand\n"
        "- **Debug** — paste buggy code to fix\n"
        "- **Optimize** — improve your code"
    )
    st.markdown("---")
    st.caption(f"Model: {MODEL_ID}")

# ──────────────────────────────────────────────────────────────
# Main UI
# ──────────────────────────────────────────────────────────────
st.title("CodeLlama Coding Assistant")
st.markdown(
    "AI-powered coding assistant using **CodeLlama 7B** via HuggingFace Inference API. "
    "No local GPU required."
)

TASKS = ["Generate Code", "Explain Code", "Debug Code", "Optimize Code"]
task  = st.selectbox("Select Task", TASKS)

LABELS = {
    "Generate Code": "Describe what you want to build:",
    "Explain Code":  "Paste the code to explain:",
    "Debug Code":    "Paste the buggy code:",
    "Optimize Code": "Paste the code to optimize:",
}
PLACEHOLDERS = {
    "Generate Code": "e.g. Write a Python function to check if a number is prime",
    "Explain Code":  "def fact(n):\n    return 1 if n<=1 else n*fact(n-1)",
    "Debug Code":    "def add(a, b)\n    return a + b\nprint(add(1,2,3))",
    "Optimize Code": "result=[]\nfor i in range(1000):\n    if i%2==0: result.append(i**2)",
}

user_input = st.text_area(LABELS[task], height=200, placeholder=PLACEHOLDERS[task])

col1, col2 = st.columns([1, 5])
with col1:
    run_btn = st.button("Run", type="primary", use_container_width=True)
with col2:
    if st.button("Clear"):
        st.rerun()

if run_btn:
    if not user_input.strip():
        st.warning("Please enter some code or a prompt first.")
    else:
        st.markdown("---")
        st.markdown(f"### Response — {task}")
        full_prompt = build_prompt(task, user_input)

        with st.expander("View prompt sent to model", expanded=False):
            st.code(full_prompt, language="text")

        with st.spinner("Generating response..."):
            result = call_model(full_prompt, max_new_tokens=max_tokens)

        if task == "Generate Code":
            if "```" in result:
                st.markdown(result)
            else:
                st.code(result, language="python")
        elif task == "Explain Code":
            st.info(result)
        else:
            st.markdown(result)

        with st.expander("Raw output"):
            st.text(result)

st.markdown("---")
st.caption("Assignment 39 - GenAI App Deployment")
