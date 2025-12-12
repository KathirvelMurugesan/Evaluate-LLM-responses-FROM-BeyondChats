def compute_latency_cost(latency):
    max_latency = 3
    latency_score = max(0, 1 - (latency / max_latency))
    return latency_score
