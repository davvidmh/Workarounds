# Lively Wallpaper sin acceso a internet

Quería usar Lively Wallpaper solo con mis videos y archivos locales, sin que revisara actualizaciones ni saliera a internet por su cuenta.

El script [Block-LivelyInternet.ps1](./Block-LivelyInternet.ps1) busca todos los `.exe` de Lively (`Lively.exe`, `Lively.UI.WinUI.exe`, `Lively.Player.WebView2.exe`, `mpv.exe`, `Lively.Watchdog.exe`, `RestartAgent.exe`) y crea reglas de bloqueo de entrada y salida en Windows Firewall.

## Uso

Abre **PowerShell como Administrador** en esta carpeta:

```powershell
# Bloquear acceso a internet
powershell -ExecutionPolicy Bypass -File .\Block-LivelyInternet.ps1

# Revisar reglas activas (no requiere admin)
powershell -ExecutionPolicy Bypass -File .\Block-LivelyInternet.ps1 -Status

# Quitar el bloqueo si luego quieres usar la galería o actualizar
powershell -ExecutionPolicy Bypass -File .\Block-LivelyInternet.ps1 -Unblock
```

También desactivé `AutoDetectOnlineStreams` y `ExtractStreamMetaData` en `%LOCALAPPDATA%\Lively Wallpaper\Settings.json`.
