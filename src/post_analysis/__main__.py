from .fourier_analysis import seasonal_fourier_transform
from .kmeans_clustering import kmeans_clusters
import numpy as np


def main() -> None:
    ts = np.sin(np.linspace(0, 10, 128))
    amps = seasonal_fourier_transform(ts, n_harmonics=3)
    X = np.stack([amps, amps * 0.5, amps * 1.5], axis=0)
    labels = kmeans_clusters(X, n_clusters=2)
    print({"amps": amps.tolist(), "labels": labels.tolist()})


if __name__ == "__main__":
    main()


