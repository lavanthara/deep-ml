import numpy as np

def gauss_seidel(A, b, n, x_ini=None):
    x = np.zeros(len(b)) if x_ini is None else x_ini
    for _ in range(n):
        for i, xi in enumerate(x):
            sum_aij_xj = 0
            for j in range(len(x)):
                if i != j:
                    xj = x[j]
                    aij = A[i, j]
                    sum_aij_xj += aij * xj
            xi = (b[i] - sum_aij_xj)/A[i, i]
            x[i] = xi
    return x
