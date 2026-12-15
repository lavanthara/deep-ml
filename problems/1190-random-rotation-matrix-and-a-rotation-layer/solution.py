def rotation_layer(X, angle):
    import numpy as np
    sin, cos = np.sin(angle), np.cos(angle)
    C = [
        [cos, -sin],
        [sin, cos]
    ]
    X = np.array(X)
    return (C @ X.T).T