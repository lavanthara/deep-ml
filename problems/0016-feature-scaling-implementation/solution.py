import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    x = data
    mu = data.mean(axis=0)
    sigma = data.std(axis=0)
    standardized_data = (x - mu)/sigma

    mn, mx = data.min(axis=0), data.max(axis=0)
    normalized_data = (x - mn)/(mx - mn)

    standardized_data = standardized_data.round(4)
    normalized_data = normalized_data.round(4)
    return standardized_data, normalized_data