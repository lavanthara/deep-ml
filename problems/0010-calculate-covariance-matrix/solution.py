def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    import numpy as np
    def Cov(i, j):
        N = len(i)
        # x_i bar
        xib = np.mean(i)
        # x_j bar
        xjb = np.mean(j)
        s = 0
        for k in range(N):
            s += (i[k] - xib) * (j[k] - xjb)
        return s/(N - 1)
    res = []
    n = len(vectors)
    for i in range(n):
        ls = []
        for j in range(n):
            c = Cov(vectors[i], vectors[j])
            ls.append(c)
        res.append(ls)
    return res