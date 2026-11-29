param(
  [string]$InitProject = "",
  [string]$Validate = ""
)
$ErrorActionPreference = "Stop"
$pyScript = Join-Path $PSScriptRoot "relay_switch.py"
if ($InitProject) {
  python $pyScript init $InitProject
} elseif ($Validate) {
  python $pyScript validate $Validate
} else {
  Write-Host "Usage: .\sync-channel.ps1 -InitProject <repo_dir> | -Validate <STATUS.md>"
  exit 2
}
