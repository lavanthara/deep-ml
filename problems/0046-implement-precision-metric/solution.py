import numpy as np
def precision(y_true, y_pred):
    # Your code here
    import numpy as np
    y, yhat = np.array(y_true), np.array(y_pred)
    TP = np.sum(
        (y == 1) & (y == yhat)
    )
    FP = np.sum(
        (yhat == 1) & (y != yhat)
    )
    res = TP/(TP + FP) if (TP + FP) > 0 else 0.0
    return res
