from src.response_model import LocalChatModel
from src.relevance import compute_relevance_score
from src.hallucination import factual_accuracy
from src.latency_cost import compute_latency_cost
from src.utils import measure_latency
from src.config import WEIGHTS

class EvaluationPipeline:

    def __init__(self):
        self.model = LocalChatModel()

    @measure_latency
    def generate(self, message):
        return self.model.generate(message)

    def evaluate(self, chat_data, ctx_data):
        user_query = chat_data["messages"][-1]["content"]
        context_docs = [c["text"] for c in ctx_data["contexts"]]

        # Step 1: Generate response
        response, latency = self.generate(user_query)

        # Step 2: Relevance
        relevance_score = compute_relevance_score(response, context_docs)

        # Step 3: Factual accuracy
        factual_score = factual_accuracy(response, context_docs)

        # Step 4: Latency cost
        latency_cost_score = compute_latency_cost(latency)

        final_score = (
            relevance_score * WEIGHTS["relevance"] +
            factual_score * WEIGHTS["factual_accuracy"] +
            latency_cost_score * WEIGHTS["latency_cost"]
        )

        return {
            "response": response,
            "scores": {
                "relevance": relevance_score,
                "factual_accuracy": factual_score,
                "latency_cost": latency_cost_score,
                "final_score": final_score
            },
            "latency": latency,
        }
