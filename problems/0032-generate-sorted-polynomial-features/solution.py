import numpy as np
from itertools import combinations_with_replacement

def polynomial_features(X, degree):
    # ✏️  Your code here
    d = X.shape[1]
    ls = [np.ones(len(X))]
    for i in range(1, degree + 1):
        p = range(d)
        permutation = combinations_with_replacement(p, i)
        for P in permutation:
            x = np.ones(len(X))
            for j in P:
                x *= X[:, j]
            ls.append(x)
    return np.sort(np.array(ls).T, axis=1)