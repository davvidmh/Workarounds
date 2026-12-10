<#
.SYNOPSIS
Bloquea o desbloquea el acceso a internet de Lively Wallpaper en Windows Firewall.
#>
[CmdletBinding()]
param(
    [string]$InstallDir = (Join-Path $env:LOCALAPPDATA "Programs\Lively Wallpaper"),
    [switch]$Unblock,
    [switch]$Status
)

$ErrorActionPreference = "Stop"
$rulePrefix = "Block Lively Wallpaper"

if ($Status) {
    $rules = Get-NetFirewallRule -ErrorAction SilentlyContinue | Where-Object { $_.DisplayName -like "$rulePrefix*" }
    if ($rules) {
        $rules | Select-Object DisplayName, Direction, Action, Enabled | Format-Table -AutoSize
    } else {
        Write-Host "No hay reglas activas de bloqueo para Lively Wallpaper."
    }
    exit 0
}

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)
if (-not $isAdmin) {
    Write-Error "Ejecuta PowerShell como Administrador para modificar Windows Firewall."
    exit 1
}

if ($Unblock) {
    $existing = Get-NetFirewallRule -ErrorAction SilentlyContinue | Where-Object { $_.DisplayName -like "$rulePrefix*" }
    if ($existing) {
        $existing | Remove-NetFirewallRule
        Write-Host "Reglas eliminadas: $($existing.Count). Lively vuelve a tener acceso a internet."
    } else {
        Write-Host "No habia reglas de bloqueo para eliminar."
    }
    exit 0
}

if (-not (Test-Path $InstallDir)) {
    Write-Error "No se encontro la carpeta de Lively Wallpaper en: $InstallDir"
    exit 1
}

$exes = Get-ChildItem -Path $InstallDir -Recurse -Filter "*.exe" | Where-Object { $_.Name -ne "unins000.exe" }
if (-not $exes) {
    Write-Error "No se encontraron ejecutables en: $InstallDir"
    exit 1
}

# Limpiar reglas previas para evitar duplicados
Get-NetFirewallRule -ErrorAction SilentlyContinue |
    Where-Object { $_.DisplayName -like "$rulePrefix*" } |
    Remove-NetFirewallRule

foreach ($exe in $exes) {
    foreach ($dir in @("Outbound", "Inbound")) {
        New-NetFirewallRule `
            -DisplayName "$rulePrefix ($($exe.Name) - $dir)" `
            -Direction $dir `
            -Program $exe.FullName `
            -Action Block `
            -Profile Any `
            -Enabled True | Out-Null
    }
    Write-Host "Bloqueado (Outbound + Inbound): $($exe.Name)"
}

Write-Host "Listo: $($exes.Count) ejecutables de Lively Wallpaper bloqueados en Windows Firewall."
