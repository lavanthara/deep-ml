
def performance_metrics(actual: list[int], predicted: list[int]) -> tuple:
    # Implement your code here
    import numpy as np
    y, yhat = np.array(actual), np.array(predicted)
    TP, FP, FN, TN = (np.sum((y == 1) & (y == yhat)), np.sum((y != 1) & (y != yhat)), 
                      np.sum((y == 1) & (y != yhat)), np.sum((y != 1) & (y == yhat)))

    confusion_matrix = [[TP, FN], [FP, TN]]

    accuracy = (TP + TN) / (TP + TN + FP + FN)

    precision = TP/(TP + FP)
    recall = TP/(TP + FN)
    f1 = (2 * precision * recall) / (precision + recall)

    specificity = TN/(TN + FP)

    negativePredictive = TN/(TN + FN)

    return confusion_matrix, round(accuracy, 3), round(f1, 3), round(specificity, 3), round(negativePredictive, 3)
