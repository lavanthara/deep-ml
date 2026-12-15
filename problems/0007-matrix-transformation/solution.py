import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    try:
        a, t, s = np.array(A), np.array(T), np.array(S)
        ti, si = np.linalg.inv(t), np.linalg.inv(s)
        return ti @ a @ s
    except:
        return -1