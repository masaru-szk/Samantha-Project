<#
.SYNOPSIS
    Generic Windows Pixi ROS 2 launcher for Issue #1 scripts.
    Keeps all ROS 2 environment variables scoped to this child process only.

.EXAMPLE
    $env:ROS2_PIXI_DIR = "C:\ros2\lyrical"
    $env:PIXI_EXE = "C:\ros2\tools\pixi.exe"
    .\run_windows_pixi.ps1 -Script selftest_utf8.py
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("env_check.py", "talker_cli.py", "listener_cli.py", "selftest_utf8.py")]
    [string]$Script,

    [int]$DomainId = 42,

    [string]$Ros2PixiDir = $env:ROS2_PIXI_DIR,

    [string]$PixiExe = $env:PIXI_EXE,

    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ScriptArgs
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not $Ros2PixiDir) {
    throw "Set -Ros2PixiDir or environment variable ROS2_PIXI_DIR to your ROS 2 Pixi directory (see docs/SETUP_ROS2.md)."
}
if (-not (Test-Path -LiteralPath (Join-Path $Ros2PixiDir "local_setup.bat"))) {
    throw "local_setup.bat not found under '$Ros2PixiDir'."
}

if (-not $PixiExe) {
    $cmd = Get-Command pixi -ErrorAction SilentlyContinue
    if ($cmd) {
        $PixiExe = $cmd.Source
    } else {
        throw "pixi executable not found on PATH. Set -PixiExe or environment variable PIXI_EXE."
    }
}

$scriptPath = Join-Path $PSScriptRoot $Script
$asciiLogDir = Join-Path $env:TEMP "samantha_ros_logs"
New-Item -ItemType Directory -Path $asciiLogDir -Force | Out-Null

$env:ROS_DOMAIN_ID = "$DomainId"
$env:ROS_AUTOMATIC_DISCOVERY_RANGE = "LOCALHOST"
$env:ROS_STATIC_PEERS = ""
$env:ROS_LOG_DIR = $asciiLogDir
$env:PYTHONUTF8 = "1"
$env:PYTHONNOUSERSITE = "1"

$escapedArgs = ""
if ($ScriptArgs) {
    $parts = $ScriptArgs | ForEach-Object {
        if ($_ -match '[\s&|<>^"]') { '"' + ($_ -replace '"', '""') + '"' } else { $_ }
    }
    $escapedArgs = " " + ($parts -join " ")
}

$tmpCmd = Join-Path $asciiLogDir ("run_" + [guid]::NewGuid().ToString("N").Substring(0, 8) + ".cmd")
$cmdLines = @(
    "@echo off",
    "call local_setup.bat >nul 2>&1",
    "python -B `"$scriptPath`"$escapedArgs",
    "exit /b %ERRORLEVEL%"
)
Set-Content -LiteralPath $tmpCmd -Value $cmdLines -Encoding ASCII

Push-Location -LiteralPath $Ros2PixiDir
try {
    & $PixiExe run --as-is cmd.exe /d /c $tmpCmd
    exit $LASTEXITCODE
} finally {
    Pop-Location
    Remove-Item -LiteralPath $tmpCmd -Force -ErrorAction SilentlyContinue
}
