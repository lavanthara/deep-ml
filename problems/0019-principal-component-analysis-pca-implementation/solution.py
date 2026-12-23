import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    # Your code here
    X = data.copy().astype(float)
    X = X - X.mean(axis=0).astype(float)
    X = X / X.std(axis=0).astype(float)
    C = (X.T @ X) / (len(X) - 1)
    eigvals, eigvecs = np.linalg.eigh(C)
    indices = np.argsort(eigvals)[::-1]
    eigvals, eigvecs = eigvals[indices], eigvecs[:, indices]
    ls, eps = [], 1e-10
    for i in range(k):
        vec = eigvecs[:, i].copy()
        for j in range(len(eigvecs[0])):
            if np.abs(vec[j]) > eps:
                if vec[j] < 0:
                    vec *= -1
                break
        ls.append(vec)
    ls = np.array(ls).T
    return ls

