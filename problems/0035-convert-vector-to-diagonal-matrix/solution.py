import numpy as np

def make_diagonal(x):
    # Your code here
    n = len(x)
    m = []
    for i in range(n):
        z = np.zeros(n)
        z[i] = x[i]
        m.append(z)
    return m