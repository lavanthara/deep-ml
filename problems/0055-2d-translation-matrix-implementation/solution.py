import numpy as np
def translate_object(points, tx, ty):
    points = np.array(points)
    move = np.array([tx, ty])
    translated_points = points + move
    return translated_points
