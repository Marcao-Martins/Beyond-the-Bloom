from pathlib import Path
from typing import Sequence


def create_train_val_split(patches_dir: str, val_ratio: float = 0.2) -> None:
    """Organiza patches em pastas train/ e val/ mantendo estrutura por classe (stub)."""
    Path(patches_dir).mkdir(parents=True, exist_ok=True)
    raise NotImplementedError("Implementar divisão treino/validação a partir dos patches")


