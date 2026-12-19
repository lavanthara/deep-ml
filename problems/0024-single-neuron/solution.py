import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    import numpy as np

    # Initialize the activation function (which is sigmoid in this problem)
    def sigmoid(z):
        return 1/(1 + np.exp(-z))
    
    # Change the type of inputs into numpy arrays
    features, labels, weights = np.array(features), np.array(labels), np.array(weights)

    probabilities = sigmoid(features @ weights.T + bias)
    mse = np.mean(
        (probabilities - labels)**2
    )
    return probabilities, mse