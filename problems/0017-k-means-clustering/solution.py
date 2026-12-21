def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    # Your code here
    import numpy as np
    centers = initial_centroids.copy()
    for iteration in range(max_iterations):
        groups = [[] for _ in range(k)]
        for point in points:
            distances = []
            for center in centers:
                distance = np.sqrt(
                    np.sum((np.array(point) - np.array(center))**2)
                )
                distances.append(distance)
            closest = np.argmin(distances)
            groups[closest].append(point)
        for i in range(k):
            group = np.array(groups[i])
            centers[i] = np.mean(group, axis=0).tolist()
        
    final_centroids = [tuple(center) for center in centers]
    return final_centroids