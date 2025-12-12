from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")


def compute_relevance_score(response, context_docs):
    response_vec = model.encode(response, convert_to_tensor=True)
    docs_vec = model.encode(context_docs, convert_to_tensor=True)

    similarity = util.cos_sim(response_vec, docs_vec)

    score = float(similarity.max())
    return max(0, min(1, score))
