# Recuperar SSH en Oracle Cloud (OCI) sin perder la VM

Me quedé sin la clave privada de mi VM en Oracle Cloud y necesitaba recuperar el acceso sin recrear la instancia ni borrar el volumen.

Probé primero con **OCI Run Command**, pero el comando se quedó en `Accepted` sin responder nunca, así que lo resolví con una sesión **Managed SSH de Bastion**.

## Lo que sí me funcionó

1. **Generé una clave permanente nueva** en mi PC (aparte de la temporal que usaría en Bastion):
   ```powershell
   ssh-keygen -t ed25519 -f "$env:USERPROFILE\.ssh\oci-recovery_ed25519" -C "oci-recovery"
   ```
2. **Entré por OCI Bastion (Managed SSH):**
   - Activé el plugin de Bastion en Oracle Cloud Agent.
   - Creé un Bastion temporal limitado a mi IP (`/32`) y una sesión Managed SSH con una **clave pública temporal distinta** a la permanente.
3. **Instalé la clave permanente en un archivo separado:**
   - La primera vez la metí en `.ssh/authorized_keys` y al cerrar Bastion el agente de Oracle la pisó/retiró.
   - Para que no la tocara, guardé mi clave pública en `.ssh/authorized_keys_permanent` (permisos `600`, dueño `opc`) y agregué esto al final de `/etc/ssh/sshd_config`:
     ```text
     Match User opc
         AuthorizedKeysFile .ssh/authorized_keys .ssh/authorized_keys_permanent
     ```
   - Validé con `sudo sshd -t` y recargué `sshd`.
4. **Probé y limpié todo lo temporal:**
   - Verifiqué la conexión directa con la nueva clave:
     ```powershell
     ssh -i "$env:USERPROFILE\.ssh\oci-recovery_ed25519" opc@<IP_VM>
     ```
   - Eliminé la sesión, el Bastion temporal, las políticas IAM temporales y desactivé el plugin; volví a probar SSH para confirmar que el acceso quedó permanente.
