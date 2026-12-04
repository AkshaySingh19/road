# One-command launcher for the project demo.
#
# Usage (from this folder):
#   powershell -ExecutionPolicy Bypass -File demo.ps1
#   powershell -ExecutionPolicy Bypass -File demo.ps1 -Quick
#   powershell -ExecutionPolicy Bypass -File demo.ps1 -Duration 300 -NoColor
param(
    [switch]$Quick,
    [switch]$NoTests,
    [switch]$NoColor,
    [int]$Duration = 240,
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$Extra
)

Set-Location -Path $PSScriptRoot

$pyArgs = @()
if ($Quick)   { $pyArgs += '--quick' }
if ($NoTests) { $pyArgs += '--no-tests' }
if ($NoColor) { $pyArgs += '--no-color' }
$pyArgs += @('--duration', "$Duration")
$pyArgs += $Extra

python demo.py @pyArgs
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
