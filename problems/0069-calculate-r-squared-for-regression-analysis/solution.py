
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    SSR = np.sum(
        (y_true - y_pred)**2
    )
    ybar = np.mean(y_true)
    SST = np.sum(
        (y_true - ybar)**2
    )
    R2 = 1 - (SSR / SST)
    return R2
