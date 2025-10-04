from __future__ import annotations

from pathlib import Path
from typing import Optional
import numpy as np
import mlflow
import mlflow.keras


def predict_directory(model_uri: str, input_dir: str, output_path: Optional[str] = None) -> np.ndarray:
    """Carrega um modelo via MLflow e realiza predições nos arquivos de `input_dir` (stub).

    Implementação real deve ler imagens, empilhar em lotes e salvar mapa de probabilidades.
    """
    model = mlflow.keras.load_model(model_uri)
    # Placeholder: entrada sintética
    dummy = np.random.rand(8, 136, 136, 3).astype("float32")
    preds = model.predict(dummy, verbose=0)
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        np.save(output_path, preds)
    return preds


