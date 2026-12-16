def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    n = len(values)
    avg = 0
    for i in range(n):
        avg += values[i]
    avg /= n
    return avg
