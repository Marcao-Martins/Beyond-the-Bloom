from pathlib import Path
from typing import Iterable
import numpy as np


def convert_to_8bit_and_patch(
    input_paths: Iterable[str], output_dir: str, patch_size: int = 136
) -> None:
    """Stub para conversão para 8-bits e criação de patches 136x136.

    A implementação real deve:
    1) Abrir raster (ex.: Rasterio) e normalizar bandas para 0-255
    2) Gerar patches não sobrepostos (ou com overlap configurável)
    3) Salvar em `output_dir` com metadados consistentes
    """
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    raise NotImplementedError("Implementar conversão para 8-bits e fatiamento em patches")


