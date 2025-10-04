Param()

$ErrorActionPreference = "Stop"

if (Get-Command dvc -ErrorAction SilentlyContinue) {
  try { dvc pull } catch { Write-Host "dvc pull falhou ou não configurado" }
  try { dvc repro } catch { Write-Host "dvc repro falhou ou não configurado" }
}

python -m src.model_training.train

if (Test-Path "src/post_analysis/__main__.py") {
  python -m src.post_analysis
}


