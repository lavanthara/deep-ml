import numpy as np

def recall(y_true, y_pred):
    """
    Calculate the recall metric for binary classification.
    
    Args:
        y_true: Array of true binary labels (0 or 1)
        y_pred: Array of predicted binary labels (0 or 1)
    
    Returns:
        Recall value as a float
    """
    # Your code here
    import numpy as np
    y, yhat = np.array(y_true), np.array(y_pred)
    TP = np.sum(
        (y == 1) & (y == yhat)
    )
    FN = np.sum(
        (y == 1) & (y != yhat)
    )
    res = TP/(TP + FN) if (TP + FN) != 0 else 0.0
    return res
