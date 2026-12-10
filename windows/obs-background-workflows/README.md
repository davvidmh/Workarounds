# Fondos en OBS (CPU y NVIDIA RTX)

Scripts en PowerShell que armé para reemplazar el fondo de mi webcam en OBS Studio (Windows) por una imagen local sin tener que usar NVIDIA Broadcast.

- **CPU:** usa `obs-backgroundremoval` 1.4.1 (sirve en cualquier PC, consume más CPU).
- **NVIDIA:** usa el filtro nativo de OBS con NVIDIA Video Effects SDK 0.7.6 Ampere (lo probé en mi RTX 3070).

## Antes de correrlo

- Cierra OBS por completo.
- Usa PowerShell 7 (`pwsh`) y ten tu cámara ya agregada a una escena.

Si no sabes el nombre exacto de tu colección o cámara:

```powershell
Get-ChildItem "$env:APPDATA/obs-studio/basic/scenes" -Filter *.json
$collection = "$env:APPDATA/obs-studio/basic/scenes/Untitled.json"
(Get-Content -LiteralPath $collection -Raw | ConvertFrom-Json).sources | Select-Object name, id
```

## Uso

```powershell
$collection = "$env:APPDATA/obs-studio/basic/scenes/Untitled.json"
$image = "$env:USERPROFILE/Downloads/fondo.webp"

# Con CPU
./scripts/Start-Workflow.ps1 -Engine CPU -Install `
  -ImagePath $image -CollectionPath $collection `
  -SceneName 'Scene' -CameraName 'Video Capture Device' `
  -CameraWidth 640 -CameraHeight 480

# O con NVIDIA (RTX serie 30)
./scripts/Start-Workflow.ps1 -Engine NVIDIA -Install `
  -ImagePath $image -CollectionPath $collection `
  -SceneName 'Scene' -CameraName 'Video Capture Device' `
  -CameraWidth 640 -CameraHeight 480
```

Si ya instalaste el motor y solo quieres cambiar entre CPU y NVIDIA, quita `-Install`. Cada cambio guarda un respaldo automático junto al JSON.

## Restaurar

Con OBS cerrado:

```powershell
./scripts/Restore-OBSCollection.ps1 -BackupPath 'ruta\al\respaldo.json' -CollectionPath $collection
```
