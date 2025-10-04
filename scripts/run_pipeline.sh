#!/usr/bin/env bash
set -euo pipefail

# Etapa 1: sincronizar dados versionados
if command -v dvc >/dev/null 2>&1; then
  dvc pull || true
fi

# Etapa 2: executar pipeline de dados
if command -v dvc >/dev/null 2>&1; then
  dvc repro || true
fi

# Etapa 3: treinamento do modelo
python -m src.model_training.train

# Etapa 4: pós-processamento (se existir script principal)
if [ -f "src/post_analysis/__main__.py" ]; then
  python -m src.post_analysis
fi


