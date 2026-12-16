def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    import numpy as np

    # Solution 1
    # ---
    # A, B = np.array(a), np.array(b)
    # try:
    #     return A @ B
    # except:
    #     return -1

    # Solution 2
    # ---
    A, B = np.array(a), np.array(b)
    if A.shape[1] != B.shape[0]:
        return -1
    else:
        mat = []
        for row in A:
            ls = []
            for i in range(B.shape[1]):
                col = B[:, i]
                ent = 0
                for k in range(len(row)):
                    ent += row[k] * col[k]
                ls.append(ent)
            mat.append(ls)
        return mat
