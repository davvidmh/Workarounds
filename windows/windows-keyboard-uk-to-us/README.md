# Teclado ANSI US escribiendo `#` en lugar de `\` en Windows

Mi teclado físico es ANSI estadounidense, pero en Windows al presionar `\` (arriba de `Enter`) me escribía `#` y `Shift + tecla izquierda del 1` me escribía `¬` en vez de `~`.

Resultó que Windows tenía **Inglés (Reino Unido — `00000809`)** como distribución principal en `HKCU:\Keyboard Layout\Preload` y **Estados Unidos (`00000409`)** en segundo lugar.

## Arreglo rápido

- Presiona **`Win + Espacio`** para cambiar al teclado **US** al instante.

## Arreglo permanente

En **Configuración → Hora e idioma → Idioma y región → Inglés (Reino Unido) → Opciones de idioma**:
1. Agrega el teclado **Estados Unidos (QWERTY)** si no está.
2. Quita el teclado **Reino Unido** para que no vuelva a activarse solo.

O en PowerShell para ver qué tienes cargado en el registro:

```powershell
Get-ItemProperty 'HKCU:\Keyboard Layout\Preload'
Get-ItemProperty 'HKCU:\Keyboard Layout\Substitutes'
```
