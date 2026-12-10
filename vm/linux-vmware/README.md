# Errores comunes en distros Linux sobre VMware

Apuntes rápidos de errores que me fueron saliendo usando distintas distros Linux en VMware Workstation y cómo los arreglé para no volver a perder tiempo.

## 1. El cursor desaparece al entrar a la VM

Metía el mouse en la máquina virtual y el puntero se volvía invisible. En `dmesg` me salía `vmwgfx: [drm] Unknown Cursor Type!`.

Lo arreglé forzando el cursor por software en Xorg. Creé `/etc/X11/xorg.conf.d/20-modesetting-swcursor.conf`:

```text
Section "Device"
    Identifier "VMware SVGA"
    Driver "modesetting"
    Option "SWcursor" "true"
EndSection
```

Después reinicié la sesión gráfica (`lightdm`, `gdm` o `sddm`, según la distro) y volvió a verse:

```bash
sudo systemctl restart lightdm
```

## 2. Error en la carpeta compartida del escritorio (`Transport endpoint is not connected`)

Después de hacer una instantánea y reiniciar la sesión gráfica, el escritorio me tiró un error diciendo que la carpeta compartida montada por FUSE no estaba conectada (`Transport endpoint is not connected`).

Resultó que en el archivo `.vmx` de la VM tenía `isolation.tools.hgfs.disable = "TRUE"`, así que VMware había desconectado las carpetas compartidas.

Lo volví a activar desde Windows:

```powershell
vmrun -T ws enableSharedFolders "ruta\a\mi\vm.vmx"
```

Y dentro de la VM monté de nuevo la carpeta y recargué el escritorio:

```bash
sudo mount -a
xfdesktop --reload
```

## 3. El teclado cambia a `latam` y dejan de funcionar `Ctrl + \`, `[` y `]`

En la terminal me dejó de funcionar `Ctrl + \` para dividir paneles. Aunque tenía `us,latam` en `/etc/default/keyboard` y en el entorno gráfico, la sesión se había quedado en el grupo 1 (`latam`), donde la tecla `\` manda `}` y rompe los atajos.

Para regresarlo al momento a teclado ANSI estadounidense (`us`):

```bash
setxkbmap -model pc104 -layout us
```

Si no quieres que vuelva a cambiarse solo, deja únicamente `us` en la configuración de distribución de teclado de tu escritorio.

## Respaldo con instantáneas

1. Apago Linux desde su terminal y espero a que VMware muestre **Powered Off**.

   ```bash
   sudo poweroff
   ```

2. Me quedó una carpeta `.vmx.lck` con la VM apagada. Desde la carpeta de VMware compruebo qué máquinas siguen encendidas.

   ```powershell
   .\vmrun.exe -T ws list
   ```

3. Copio la VM con sus instantáneas, omito los bloqueos temporales y espero a que termine antes de encenderla.

   ```powershell
   $origen = Read-Host 'Carpeta de la VM que contiene el .vmx'
   $destino = Read-Host 'Carpeta de respaldos en otro disco'
   $nombre = Split-Path -Leaf $origen
   robocopy $origen (Join-Path $destino "$nombre-$(Get-Date -Format yyyyMMdd-HHmmss)") /E /J /R:1 /W:1 /XD *.lck /XF *.lck
   ```

## Historial de Zsh en Kali

Antes de grabar una práctica, vacío el historial de Zsh de Kali. Los comandos que escribo después vuelven a guardarse y puedo recuperarlos con ↑.

1. Cierro las demás terminales de Zsh para que no vuelvan a escribir su historial al salir.
2. Desde la carpeta donde guardé [limpiar-historial.sh](./limpiar-historial.sh), dejo de guardar el historial de la sesión actual, ejecuto el script y reinicio Zsh.

   ```zsh
   unset HISTFILE && sh ./limpiar-historial.sh && exec zsh
   ```

3. Pulso ↑ para comprobar que el historial está vacío. Escribo un comando nuevo y vuelvo a pulsar ↑ para comprobar que lo recupero.

## Wireshark para grabar en Kali

Al grabar una práctica, vi el nombre de mi equipo Windows en un anuncio de red que llegó a Kali por VMware. Preparé un lanzador con un filtro de captura para ese adaptador y un filtro de visualización para el nombre.

1. Identifico mi interfaz de captura en Kali con `ip -br addr` y tomo la MAC y las IP del adaptador VMware correspondiente en Windows.
2. Desde la carpeta de [wireshark-grabacion.py](./wireshark-grabacion.py), inicio Wireshark desde la terminal. Sustituyo la interfaz y las direcciones de ejemplo por las de mi laboratorio.

   ```bash
   python3 ./wireshark-grabacion.py eth1 02:00:00:00:00:01 192.0.2.1
   ```

3. Escribo el nombre cuando me lo pide. La terminal oculta lo que tecleo y Wireshark inicia la captura con los filtros puestos.

El filtro de captura excluye los paquetes del adaptador. El filtro de visualización oculta coincidencias con el nombre en los bytes visibles para Wireshark, por lo que reviso el video y cualquier captura antes de compartirlos.

## QTerminal conserva el zoom al dividir paneles

En QTerminal 2.4.0, después de cambiar el zoom, el panel nuevo arrancaba con el tamaño base de la fuente. El [parche](./qterminal-heredar-zoom.patch) copia la fuente del panel que divido, incluido su tamaño actual. [Código base de QTerminal 2.4.0](https://github.com/lxqt/qterminal/tree/2.4.0)

1. Desde la carpeta de este apunte, descargo el código de QTerminal 2.4.0 y aplico el parche.

   ```bash
   parche=$(realpath ./qterminal-heredar-zoom.patch)
   git clone --depth 1 --branch 2.4.0 https://github.com/lxqt/qterminal.git qterminal-zoom
   cd qterminal-zoom
   patch -p1 -i "$parche"
   ```

2. Compilo con `cmake`, `lxqt-build-tools`, `qt6-base-dev`, `qt6-l10n-tools`, `libqtermwidget-dev`, `liblayershellqtinterface-dev`, `libx11-dev` y `libutf8proc-dev`. Si tengo `Qt6LinguistTools` en un directorio de compilación aparte, paso su ruta con `-DQt6LinguistTools_DIR`.

   ```bash
   cmake -S . -B build -DBUILD_TESTS=OFF -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
   cmake --build build --parallel 4
   ```

3. Instalo el ejecutable en mi cuenta. En mi copia del lanzador del menú, `Exec` apunta a este mismo binario.

   ```bash
   install -Dm755 build/qterminal "$HOME/.local/bin/qterminal"
   "$HOME/.local/bin/qterminal"
   ```

4. Cambio el zoom y divido el panel hacia el lado y hacia abajo para comprobar que el panel nuevo conserva el tamaño. Probé que heredaba 15 puntos al dividir lado a lado y 13 al dividir arriba y abajo, con 14 como tamaño base.
