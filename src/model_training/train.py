from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Any

import yaml
import mlflow
import mlflow.keras
from tensorflow import keras

from .model_architecture import build_vgg16_like


def load_yaml(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main() -> None:
    config = load_yaml("config.yaml")
    params = load_yaml("params.yaml")

    mlruns_dir = Path(config["paths"]["mlruns_dir"]).as_posix()
    os.environ.setdefault("MLFLOW_TRACKING_URI", f"file://{Path(mlruns_dir).resolve().as_posix()}")

    image_h, image_w = params["data"]["image_size"]
    channels = params["data"]["channels"]
    input_shape = (image_h, image_w, channels)

    learning_rate = float(params["training"]["learning_rate"])
    batch_size = int(params["training"]["batch_size"])
    epochs = int(params["training"]["epochs"])
    validation_split = float(params["training"]["validation_split"])
    loss_name = str(params["training"]["loss"])  # e.g., 'binary_crossentropy'

    with mlflow.start_run():
        # Log params and tags
        for k, v in params["training"].items():
            mlflow.log_param(f"training.{k}", v)
        for k, v in params.get("tags", {}).items():
            mlflow.set_tag(k, v)

        model = build_vgg16_like(input_shape=input_shape)

        optimizer_name = str(params["training"]["optimizer"]).lower()
        if optimizer_name == "rmsprop":
            optimizer = keras.optimizers.RMSprop(learning_rate=learning_rate)
        elif optimizer_name == "adam":
            optimizer = keras.optimizers.Adam(learning_rate=learning_rate)
        else:
            raise ValueError(f"Optimizer não suportado: {optimizer_name}")

        model.compile(optimizer=optimizer, loss=loss_name, metrics=params["training"]["metrics"])

        # Placeholder synthetic data to keep scaffold runnable
        import numpy as np

        num_samples = 100
        x = np.random.rand(num_samples, image_h, image_w, channels).astype("float32")
        y = (np.random.rand(num_samples) > 0.5).astype("float32")

        history = model.fit(
            x,
            y,
            batch_size=batch_size,
            epochs=epochs,
            validation_split=validation_split,
            verbose=0,
        )

        # Log metrics
        for epoch_idx, (loss, val_loss) in enumerate(
            zip(history.history.get("loss", []), history.history.get("val_loss", []))
        ):
            mlflow.log_metric("loss", float(loss), step=epoch_idx)
            mlflow.log_metric("val_loss", float(val_loss), step=epoch_idx)

        if "accuracy" in history.history:
            for epoch_idx, (acc, val_acc) in enumerate(
                zip(history.history.get("accuracy", []), history.history.get("val_accuracy", []))
            ):
                mlflow.log_metric("accuracy", float(acc), step=epoch_idx)
                mlflow.log_metric("val_accuracy", float(val_acc), step=epoch_idx)

        # Log model
        mlflow.keras.log_model(model, artifact_path="model")


if __name__ == "__main__":
    main()


