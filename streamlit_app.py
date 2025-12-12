import os
import streamlit as st
from src.evaluator import EvaluationPipeline
from src.utils import load_json

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# File paths
CHAT_PATH = os.path.join(BASE_DIR, "data", "sample_chat.json")
CTX_PATH = os.path.join(BASE_DIR, "data", "sample_context.json")

def ensure_file(path: str, filename: str):
    if not os.path.exists(path):
        st.error(f"❌ '{filename}' not found at:\n{path}")
        st.stop()

# Streamlit App
st.set_page_config(page_title="Chat Evaluation Pipeline", layout="wide")
st.title("💬 Chat Evaluation Pipeline")

# Ensure files exist
ensure_file(CHAT_PATH, "sample_chat.json")
ensure_file(CTX_PATH, "sample_context.json")

# File uploader (optional to override default files)
chat_file = st.file_uploader("Upload chat JSON file", type=["json"])
ctx_file = st.file_uploader("Upload context JSON file", type=["json"])

# Load JSON
try:
    chat_data = load_json(chat_file.name) if chat_file else load_json(CHAT_PATH)
    ctx_data = load_json(ctx_file.name) if ctx_file else load_json(CTX_PATH)
except Exception as e:
    st.error(f"Error loading JSON: {e}")
    st.stop()

st.subheader("Chat Data")
st.json(chat_data)

st.subheader("Context Data")
st.json(ctx_data)

# Evaluate
pipeline = EvaluationPipeline()
if st.button("Run Evaluation"):
    st.info("Evaluating...")
    result = pipeline.evaluate(chat_data, ctx_data)
    st.success("✅ Evaluation Completed")
    st.subheader("Evaluation Result")
    st.json(result)
