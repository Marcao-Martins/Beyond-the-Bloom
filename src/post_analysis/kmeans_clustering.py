import numpy as np
from sklearn.cluster import KMeans


def kmeans_clusters(features: np.ndarray, n_clusters: int = 3, random_state: int = 42) -> np.ndarray:
    """Executa K-Means sobre `features` e retorna rótulos."""
    if features.ndim != 2:
        raise ValueError("features deve ser 2D (amostras x atributos)")
    km = KMeans(n_clusters=n_clusters, n_init=10, random_state=random_state)
    labels = km.fit_predict(features)
    return labels


