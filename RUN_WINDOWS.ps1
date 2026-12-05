Set-Location -Path $PSScriptRoot
Write-Host "=== HazhirMarket Clean Edition - PowerShell Launcher ===" -ForegroundColor Yellow

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    python -m venv .venv
}

& ".\.venv\Scripts\python.exe" -c "import django" 2>$null
if ($LASTEXITCODE -ne 0) {
    & ".\.venv\Scripts\pip.exe" install -r requirements.txt
}

& ".\.venv\Scripts\python.exe" manage.py migrate
& ".\.venv\Scripts\python.exe" manage.py seed_hazhir_clean
& ".\.venv\Scripts\python.exe" manage.py test
Start-Process "http://127.0.0.1:8000/"
& ".\.venv\Scripts\python.exe" manage.py runserver
