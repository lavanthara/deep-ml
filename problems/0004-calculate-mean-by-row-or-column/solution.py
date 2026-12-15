def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    import numpy as np
    m = np.array(matrix)
    if mode == 'column':
        return m.mean(axis=0)
    elif mode == 'row':
        return m.mean(axis=1)