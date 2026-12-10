# Scripts de OpenRGB

Scripts en Python y `.bat` que armé para dejar las luces de mi PC en blanco fijo con OpenRGB y evitar varios dolores de cabeza (la GPU Gigabyte regresando a azul sola, el acrílico del AIO viéndose amarillento y Armoury Crate bloqueando el bus SMBus).

Mi equipo: Asus ROG Strix LC AIO, Gigabyte RTX 3070 Gaming OC, Corsair Dominator Platinum DDR4, Asus Prime B550M-A y periféricos Razer.

## Qué trae

- `sync_white.py` — Pone todo en blanco y ajusta el AIO a un tono un poco más frío (`100, 180, 255`) para que a través del acrílico se vea blanco real y no crema.
- `keeper.py` — Mantiene viva la conexión cada 15s para que el firmware de Gigabyte no regrese el logo a azul.
- `effects.py` / `dynamic_desktop.py` — Animaciones simples y luz reactiva a la pantalla (`run_dynamic_desktop.bat` para lanzarlo).
- `run_admin.bat` — Mata procesos de Asus Armoury Crate que bloquean el bus, inicia PawnIO y abre OpenRGB como admin para detectar la RAM Corsair.
- `clean_asus.bat` — Detiene y deshabilita servicios sobrantes de Asus.
- `install_autostart.bat` — Crea una tarea programada al iniciar sesión sin pedir UAC cada vez.

## Uso rápido

1. Instala [OpenRGB](https://openrgb.org/) y [PawnIO](https://pawnio.eu/) (para la RAM en Windows).
2. Instala el cliente de Python:
   ```powershell
   pip install openrgb-python
   ```
3. Abre OpenRGB con el servidor SDK activo (`OpenRGB.exe --server`) y corre:
   ```powershell
   python sync_white.py
   ```

Nota: la línea naranja de audio de la Asus Prime B550M-A es LED ámbar fijo (no RGB); para apagarla hay que desactivar *Audio Lighting* en el BIOS.
