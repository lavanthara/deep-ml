import numpy as np

def phi_transform(data: list[float], degree: int) -> list[list[float]]:
    """
    Perform a Phi Transformation to map input features into a higher-dimensional space by generating polynomial features.

    Args:
        data (list[float]): A list of numerical values to transform.
        degree (int): The degree of the polynomial expansion.

    """
    # Your code here
    if degree < 0:
        return []
    X = np.array(data)
    x = np.ones(len(X))
    for i in range(1, degree + 1):
        x = np.column_stack((x, X**i))
    return x