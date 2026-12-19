
import numpy as np

def rmse(y_true, y_pred):
    # Write your code here

    # Error handling
    if (y_true.shape != y_pred.shape) or (np.size(y_true) == 0):
        raise ValueError

    mse = np.mean(
        (y_true - y_pred)**2
    )
    rmse_res = np.sqrt(mse)
    return round(rmse_res,3)
