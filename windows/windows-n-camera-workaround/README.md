# Webcam en Windows N (Media Feature Pack)

En Windows 11 Pro N la cámara me tiraba *"You need a media feature pack"* y al intentar instalarlo de forma normal fallaba con `0x800f0991`.

Lo que me destrabó el problema fue instalar la capacidad con `-LimitAccess` para que usara los archivos locales en lugar de atascarse con Windows Update, y luego reiniciar:

```powershell
Add-WindowsCapability -Online -Name 'Media.MediaFeaturePack~~~~0.0.1.0' -LimitAccess
```

## Scripts que dejé aquí

Abre PowerShell de 64 bits como administrador:

```powershell
# Ver estado sin instalar nada
.\Repair-MediaFeaturePack.ps1

# Instalar Media Feature Pack con -LimitAccess
.\Repair-MediaFeaturePack.ps1 -Install
```

Si pide reinicio (`InstallPending`), reinicia Windows y vuelve a correr `.\Repair-MediaFeaturePack.ps1` para confirmar que ya sale `Installed`.

## Probar la webcam rápido con Python

```powershell
py -m pip install -r requirements.txt
py .\capture_photo.py --output .\foto-prueba.jpg
```

Abre `foto-prueba.jpg` para comprobar que realmente capturó imagen.
