Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Animake Studios - Website Server" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting web server on port 3000..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Website will be available at:" -ForegroundColor White
Write-Host "  http://localhost:3000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Set-Location $PSScriptRoot
Start-Process "http://localhost:3000"
python -m http.server 3000
