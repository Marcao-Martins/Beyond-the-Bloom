## Estratégia de MLOps

Este documento descreve como o repositório implementa reprodutibilidade, automação e rastreabilidade usando MLflow e DVC.

### Versionamento de código e colaboração
- Git + GitHub para branching (trunk-based com PRs curtos, testes e lint obrigatórios)
- GitHub Actions para linting e testing

### Versionamento e orquestração de dados (DVC)
- `dvc add` para rastrear dados brutos e artefatos grandes
- `dvc.yaml` compõe estágios: pré-processamento, treinamento e pós-análise
- Remoto de armazenamento (S3/GCS/Azure) recomendado para escala

### Rastreamento de experimentos (MLflow)
- Parâmetros, métricas, artefatos e código logados por execução
- Registro de modelos via `mlflow.keras.log_model`
- Tags para versão do dataset e arquitetura do modelo

### Configuração e parâmetros
- `config.yaml` para caminhos e fontes
- `params.yaml` para hiperparâmetros e parâmetros do pipeline

### CI/CD
- Lint (Black + Flake8) em cada push/PR
- Testes (Pytest) em cada push/PR

### Segurança e governança
- Secrets do remoto DVC e de MLflow (se remoto) via GitHub Secrets
- Revisões de PR obrigatórias antes de merge


