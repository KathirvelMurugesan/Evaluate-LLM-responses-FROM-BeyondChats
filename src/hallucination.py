# hallucination.py
from transformers import pipeline

# Load local question-answering model
qa_model = pipeline(
    "question-answering",
    model="deepset/roberta-base-squad2",
    tokenizer="deepset/roberta-base-squad2"
)

def factual_accuracy(response, context_docs):
    """
    Checks how factually accurate the response is by comparing it
    with each context document using a QA model.

    Returns a score between 0 and 1.
    """

    scores = []

    for ctx in context_docs:
        try:
            ans = qa_model(question=response, context=ctx)
            score = ans.get("score", 0)
            scores.append(score)
        except Exception as e:
            print("Error during factual check:", e)
            scores.append(0)

    if not scores:
        return 0

    return sum(scores) / len(scores)


# ---------------------------
# TEST (Runs only if executed directly)
# ---------------------------
if __name__ == "__main__":
    print("Device set to use CPU")

    # Example context from your vector DB
    context_data = [
        "Supervised learning is a type of machine learning where a model is trained using labeled data."
    ]

    # Example AI response to evaluate
    response_text = "Supervised learning uses labeled datasets to train models."

    score = factual_accuracy(response_text, context_data)

    print("\n=== FACTUAL ACCURACY TEST ===")
    print("Response:", response_text)
    print("Score:", score)
