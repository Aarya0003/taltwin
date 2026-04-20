# PowerShell script to download Piper voice models

$targetDir = "backend\assets\models\piper"
$baseUrl = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US"

# Create directory if it doesn't exist
New-Item -ItemType Directory -Force -Path $targetDir | Out-Null

Write-Host "Downloading Piper voice models..." -ForegroundColor Cyan
Write-Host "Target directory: $targetDir" -ForegroundColor Yellow
Write-Host ""

# Male voice (lessac)
Write-Host "[1/4] Downloading male voice model..." -ForegroundColor Green
$maleModel = "$baseUrl/lessac/medium/en_US-lessac-medium.onnx"
$maleConfig = "$baseUrl/lessac/medium/en_US-lessac-medium.onnx.json"

Invoke-WebRequest -Uri $maleModel -OutFile "$targetDir\en_US-lessac-medium.onnx"
Write-Host "  ✓ en_US-lessac-medium.onnx" -ForegroundColor Gray

Invoke-WebRequest -Uri $maleConfig -OutFile "$targetDir\en_US-lessac-medium.onnx.json"
Write-Host "  ✓ en_US-lessac-medium.onnx.json" -ForegroundColor Gray

# Female voice (amy)
Write-Host "[2/4] Downloading female voice model..." -ForegroundColor Green
$femaleModel = "$baseUrl/amy/medium/en_US-amy-medium.onnx"
$femaleConfig = "$baseUrl/amy/medium/en_US-amy-medium.onnx.json"

Invoke-WebRequest -Uri $femaleModel -OutFile "$targetDir\en_US-amy-medium.onnx"
Write-Host "  ✓ en_US-amy-medium.onnx" -ForegroundColor Gray

Invoke-WebRequest -Uri $femaleConfig -OutFile "$targetDir\en_US-amy-medium.onnx.json"
Write-Host "  ✓ en_US-amy-medium.onnx.json" -ForegroundColor Gray

Write-Host ""
Write-Host "✅ All voice models downloaded successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "Files installed in: $targetDir" -ForegroundColor Yellow
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Restart the backend server (it will auto-reload)" -ForegroundColor White
Write-Host "2. Open frontend/index.html in your browser" -ForegroundColor White
Write-Host "3. Go to Debate mode and test with toggle OFF (Piper)" -ForegroundColor White
Write-Host ""
