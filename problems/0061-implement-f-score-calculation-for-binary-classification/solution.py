import numpy as np

def f_score(y_true, y_pred, beta):
    """
    Calculate F-Score for a binary classification task.

    :param y_true: Numpy array of true labels
    :param y_pred: Numpy array of predicted labels
    :param beta: Weight of recall relative to precision (beta > 1 favours recall)
    :return: F-Score rounded to three decimal places
    """
    y, yhat = y_true, y_pred
    TP, TN = np.sum((yhat == 1) & (y == yhat)), np.sum((yhat == 0) & (y == yhat))
    FP, FN = np.sum((yhat == 1) & (y != yhat)), np.sum((yhat == 0) & (y != yhat))
    P, R = TP/(TP + FP), TP/(TP + FN)
    F = (1 + beta**2) * (P * R) / (beta**2 * P + R)
    return F.round(3)
