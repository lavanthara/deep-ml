def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    import numpy as np
    m = np.array(matrix)


    # Solution 1
    # return np.linalg.eigvals(m).real


    # Solution 2
    a, b = m[0]
    c, d = m[1]
    trace, det = a + d, a*d - b*c
    # lambda = ( -b +- sqrt(b^2 - 4ac) ) / 2
    a, b, c = 1, -trace, det
    lam1 = (-b + np.sqrt(b**2 - 4*a*c)) / 2*a
    lam2 = (-b - np.sqrt(b**2 - 4*a*c)) / 2*a
    return np.array([lam1, lam2])
    