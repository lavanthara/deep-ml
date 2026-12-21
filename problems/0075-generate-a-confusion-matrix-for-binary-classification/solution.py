
from collections import Counter

def confusion_matrix(data):
    # Implement the function here
    import numpy as np
    m = np.array(data)
    y, yhat = m[:, 0], m[:, 1]
    TP = np.sum(
        (y == 1) & (y == yhat)
    )
    FN = np.sum(
        (y == 1) & (y != yhat)
    )
    FP = np.sum(
        (y == 0) & (y != yhat)
    )
    TN = np.sum(
        (y == 0) & (y == yhat)
    )
    return [[TP, FN], [FP, TN]]
