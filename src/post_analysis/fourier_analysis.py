import numpy as np


def seasonal_fourier_transform(time_series: np.ndarray, n_harmonics: int = 3) -> np.ndarray:
    """Stub: aplica análise espectral simples e retorna amplitudes principais."""
    if time_series.ndim != 1:
        raise ValueError("time_series deve ser 1D")
    # Placeholder: FFT e top-k amplitudes
    spectrum = np.fft.rfft(time_series)
    amplitudes = np.abs(spectrum)
    idx = np.argsort(amplitudes)[-n_harmonics:]
    return amplitudes[idx]


