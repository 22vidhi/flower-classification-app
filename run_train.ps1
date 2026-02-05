
$py = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
$script = Join-Path $PSScriptRoot "train_model.py"
if (Test-Path $py) {
    & $py $script
} else {
    Write-Error "No virtual environment found at .venv. Create one: 'python -m venv .venv' and install requirements: '.venv\Scripts\pip.exe install -r requirements.txt'"
    exit 1
}
