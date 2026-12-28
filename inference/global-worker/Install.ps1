[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$files = @{
    'SKILL.md' = Join-Path $env:USERPROFILE '.agents\skills\freellm-worker'
    'Invoke-Worker.ps1' = Join-Path $env:USERPROFILE 'tools\freellm-worker'
}
foreach ($name in $files.Keys) {
    $source = Join-Path $PSScriptRoot $name
    $target = Join-Path $files[$name] $name
    if (Test-Path -LiteralPath $target) {
        if ((Get-FileHash -LiteralPath $source).Hash -ne (Get-FileHash -LiteralPath $target).Hash) {
            throw "Existing file differs at $target"
        }
    }
}
foreach ($name in $files.Keys) {
    $target = Join-Path $files[$name] $name
    if (!(Test-Path -LiteralPath $target)) {
        [System.IO.Directory]::CreateDirectory($files[$name]) | Out-Null
        [System.IO.File]::Copy((Join-Path $PSScriptRoot $name), $target, $false)
    }
    Write-Output $target
}
