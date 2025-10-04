import numpy as np
from src.post_analysis.fourier_analysis import seasonal_fourier_transform
from src.post_analysis.kmeans_clustering import kmeans_clusters


def test_fourier_transform_shape():
    ts = np.sin(np.linspace(0, 10, 128))
    amps = seasonal_fourier_transform(ts, n_harmonics=3)
    assert amps.shape == (3,)


def test_kmeans_labels_shape():
    rng = np.random.default_rng(42)
    X = rng.normal(size=(20, 4))
    labels = kmeans_clusters(X, n_clusters=2)
    assert labels.shape == (20,)


