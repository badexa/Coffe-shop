# Calisto Coffee Shop - PowerShell Run Script

Write-Host "========================================"
Write-Host "  CALISTO COFFEE SHOP - STARTUP"
Write-Host "========================================"
Write-Host ""

# Check if Python is installed
$pythonCheck = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python 3.7+ from https://www.python.org/"
    Write-Host "Make sure to check 'Add Python to PATH' during installation"
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "[1] Python found" -ForegroundColor Green
python --version
Write-Host ""

# Check if venv exists, if not create it
if (!(Test-Path "venv")) {
    Write-Host "[2] Creating virtual environment..." -ForegroundColor Green
    python -m venv venv
    Write-Host "    Virtual environment created" -ForegroundColor Green
    Write-Host ""
}

# Activate virtual environment
Write-Host "[3] Activating virtual environment..." -ForegroundColor Green
& venv\Scripts\Activate.ps1
Write-Host "    Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Install/upgrade dependencies
Write-Host "[4] Installing dependencies..." -ForegroundColor Green
pip install -r requirements.txt
Write-Host "    Dependencies installed" -ForegroundColor Green
Write-Host ""

# Run the Flask app
Write-Host "[5] Starting Calisto Coffee Shop..." -ForegroundColor Green
Write-Host "========================================"
Write-Host ""
Write-Host "Opening at: http://localhost:5000" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the server"
Write-Host ""
python app.py