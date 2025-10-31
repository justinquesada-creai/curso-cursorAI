# Script simple para iniciar el frontend
Write-Host "Starting Frontend..." -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop" -ForegroundColor Yellow
Write-Host ""

# Cambiar al directorio del frontend
Set-Location $PSScriptRoot

# Iniciar el servidor
pnpm run dev

