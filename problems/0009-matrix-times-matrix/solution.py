def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    import numpy as np
    A, B = np.array(a), np.array(b)
    try:
        return A @ B
    except:
        return -1