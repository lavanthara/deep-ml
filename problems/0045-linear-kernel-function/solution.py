import numpy as np

def kernel_function(x1, x2):
    # Your code here
    res = 0
    for i in range(len(x1)):
        res += x1[i] * x2[i]
    return res
