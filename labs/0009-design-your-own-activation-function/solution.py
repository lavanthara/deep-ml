# --- cell 1 ---
import numpy as np

def activation(x):
    '''
    Apply an activation function element-wise.
    
    Args:
        x: numpy array of any shape (raw neuron outputs)
    
    Returns:
        numpy array of same shape (activated outputs)
    
    Requirements:
        - Must be non-linear (not just returning x)
        - Must work on arrays of any shape
        - Must be deterministic
    '''
    # TODO: Implement your activation function
    # def sigmoid(x):
        # return 1 / (1 + np.exp(-x))
    # 
    # def softplus(x):
        # return np.log(1 + np.exp(x))
    # result = sigmoid(x) * softplus(x)
    
    # Leaky relu
    result = np.where(x > 0, x, 0.01*x)
    
    return result