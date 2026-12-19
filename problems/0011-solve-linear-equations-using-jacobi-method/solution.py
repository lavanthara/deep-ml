import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    ls = [A[i, i] for i in range(len(A))]
    diagonal = np.array(ls)
    x = np.zeros(len(b))
    for _ in range(n):
        old_x = x.copy()
        for i in range(len(x)):
            aij_xj_sum = 0
            for j in range(len(x)):
                if i != j:
                    aij_xj_sum += A[i, j] * old_x[j]
            x[i] = (b[i] - aij_xj_sum)/diagonal[i]
    return x