import numpy as np

def shuffle_data(X, y, seed=None):
    # Your code here
    np.random.seed(seed)
    n = X.shape[0]
    indices = np.arange(n)
    np.random.shuffle(indices)
    return X[indices], y[indices]