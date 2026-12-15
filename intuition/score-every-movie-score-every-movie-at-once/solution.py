def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    import numpy as np
    ls = []
    print(taste)
    for movie in movies:
        res = 0
        # print(movie)
        for j in range(len(movie)):
            res += movie[j] * taste[j]
        ls.append(res)
    return ls

