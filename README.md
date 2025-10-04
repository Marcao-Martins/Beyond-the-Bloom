## Beyond the Bloom – MLOps scaffold (MLflow + DVC)

Repositório modular para reproduzir e evoluir o estudo "The flowering of Atlantic Forest Pleroma trees" com práticas de MLOps focadas em reprodutibilidade, automação e rastreabilidade usando MLflow e DVC.

### Principais recursos
- Estrutura `src/` modular com etapas de ingestão, feature engineering, treinamento, inferência e pós-análise
- Rastreamento de experimentos com MLflow (parâmetros, métricas e modelos)
- Versionamento e orquestração de dados com DVC
- CI com lint e testes básicos (GitHub Actions)
- Configuração centralizada via `config.yaml` e `params.yaml`

### Pré-requisitos
- Python >= 3.10
- Git
- (Opcional) DVC instalado localmente para pipelines de dados

### Instalação

Instale apenas o núcleo (leve):

```bash
pip install -e .
```

Para treinar modelos e rastrear com MLflow (extras):

```bash
pip install -e .[ml]
```

Para desenvolvimento (linting e testes):

```bash
pip install -e .[dev]
```

### Estrutura do repositório (resumo)

```
.github/workflows/   # CI (linting e testing)
data/                # 01_raw, 02_intermediate, 03_processed, 04_results
docs/                # Documentação
models/              # Modelos versionados (via DVC opcional)
notebooks/           # Exploração e protótipos
scripts/             # Orquestração de pipeline
src/                 # Código-fonte modular (ingestão, features, treino, inferência, análise)
tests/               # Testes unitários e integração
config.yaml          # Configurações de caminhos e fontes de dados
params.yaml          # Hiperparâmetros e parâmetros de pipeline
dvc.yaml             # Pipeline DVC (dados)
pyproject.toml       # Dependências e metadados
```

### DVC – dados e pipeline

1) Inicialize e configure o remoto (exemplo S3):

```bash
dvc init
dvc remote add -d storage s3://meu-bucket/dvc/beyond-the-bloom
```

2) Rastreie dados brutos (exemplo):

```bash
dvc add data/01_raw
git add data/01_raw.dvc .gitignore
git commit -m "Track raw data with DVC"
```

3) Rode o pipeline de dados:

```bash
dvc repro
```

### MLflow – experimentos

O script `src/model_training/train.py` integra MLflow:
- `mlflow.start_run()` para iniciar um experimento
- `mlflow.log_param()` para hiperparâmetros
- `mlflow.log_metric()` para métricas
- `mlflow.keras.log_model()` para registrar o modelo Keras

Para iniciar o UI local:

```bash
mlflow ui --backend-store-uri ./mlruns
```

### Execução do pipeline

Linux/macOS (Bash):

```bash
bash scripts/run_pipeline.sh
```

Windows (PowerShell):

```powershell
pwsh -File scripts/run_pipeline.ps1
```

### Notas
- Dependências pesadas (TensorFlow, MLflow, GDAL/Geo libs) estão em extras para manter a instalação padrão leve. Instale `.[ml]` e/ou `.[geo]` quando necessário.
- Os módulos possuem stubs iniciais e podem ser refinados conforme os dados reais fiquem disponíveis.


