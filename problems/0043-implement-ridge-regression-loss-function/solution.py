import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    # Your code here
    loss = np.mean((y - X @ w)**2) + alpha * w.T @ w
    return loss
