import os
import sys
from src.evaluator import EvaluationPipeline
from src.utils import load_json

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data file paths
CHAT_PATH = os.path.join(BASE_DIR, "data", "sample_chat.json")
CTX_PATH = os.path.join(BASE_DIR, "data", "sample_context.json")

def ensure_file(path: str, filename: str):
    """Check whether required JSON files exist."""
    if not os.path.exists(path):
        print(f"\n❌ ERROR: '{filename}' was NOT found at:\n{path}")
        print("➡ FIX: Create the file inside your project folder: data/" + filename)
        sys.exit(1)

if __name__ == "__main__":

    print("Loading data from:", CHAT_PATH)
    print("Loading context from:", CTX_PATH)

    # Ensure files exist
    ensure_file(CHAT_PATH, "sample_chat.json")
    ensure_file(CTX_PATH, "sample_context.json")

    # Load JSON data
    chat = load_json(CHAT_PATH)
    ctx = load_json(CTX_PATH)

    # Initialize evaluation pipeline
    pipeline = EvaluationPipeline()

    print("\nEvaluating...")
    result = pipeline.evaluate(chat, ctx)

    print("\n=== FINAL EVALUATION RESULT ===")
    print(result)
