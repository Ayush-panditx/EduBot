# ===================================================
# Edu-BOT Data Version Control (DVC) Setup & Helper
# ===================================================

Write-Host "Checking DVC status..." -ForegroundColor Cyan
& ".\backend\venv\Scripts\dvc.exe" status

Write-Host "`nDVC Remotes:" -ForegroundColor Cyan
& ".\backend\venv\Scripts\dvc.exe" remote list

Write-Host "`nTo track newly added files/folders:" -ForegroundColor Yellow
Write-Host "  .\backend\venv\Scripts\dvc.exe add backend/uploads"
Write-Host "  .\backend\venv\Scripts\dvc.exe add backend/chroma_db"
Write-Host "  .\backend\venv\Scripts\dvc.exe push"

Write-Host "`nTo pull latest data files on a new machine:" -ForegroundColor Yellow
Write-Host "  .\backend\venv\Scripts\dvc.exe pull"

