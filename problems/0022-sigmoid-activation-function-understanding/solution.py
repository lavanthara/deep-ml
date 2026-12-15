import math

def sigmoid(z: float) -> float:
    #Your code here
    import numpy as np
    return 1/(1 + np.exp(-z))