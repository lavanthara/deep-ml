import numpy as np

def accuracy_score(y_true, y_pred):
    # Your code here
    T = 0
    n = 0
    for i in range(len(y_true)):
        if y_true[i] == y_pred[i]:
            T += 1
        n += 1
    return T/n