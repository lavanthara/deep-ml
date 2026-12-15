import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    import numpy as np
    arr = np.array(scores)
    p = np.exp(arr - np.max(arr))
    p /= np.sum(p)
    return p
