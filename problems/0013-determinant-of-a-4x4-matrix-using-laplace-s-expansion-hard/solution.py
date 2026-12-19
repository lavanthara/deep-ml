def determinant_4x4(matrix: list[list[int|float]]) -> float:
    # Your recursive implementation here
    import numpy as np
    def det(x):
        m = np.array(x)
        if m.shape[0] == 2:
            a, b = m[0]
            c, d = m[1]
            return a*d - b*c
        else:
            res = 0
            for i in range(m.shape[1]):
                coef = m[0, i]
                col_mask = [j for j in range(m.shape[1]) if j != i]
                u = m[1:, col_mask]
                res += (-1)**i * coef * det(u)
            return res
    return det(matrix)
        