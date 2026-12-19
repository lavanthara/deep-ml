def transform_basis(B: list[list[int]], C: list[list[int]]) -> list[list[float]]:
    import numpy as np
    B, C = np.array(B), np.array(C)
    P = np.linalg.inv(C) @ B
    return P