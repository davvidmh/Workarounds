# Protección de rutas de HTB con OpenVPN en Kali

Fecha: `2026-12-04`

Preparé Kali para seguir usando mi laboratorio local mientras trabajo en Starting Point. Uso un perfil privado de OpenVPN y bloqueo las redes de HTB cuando una ruta intenta salir por fuera del túnel.

## Configuración

1. Copio mi perfil de Starting Point dentro de Kali con permisos `600`. En los ejemplos, `perfil` contiene la ruta al `.ovpn` que descargué.

   ```bash
   sudo install -m 600 "$perfil" /etc/openvpn/client/htb-starting-point.conf
   sudoedit /etc/openvpn/client/htb-starting-point.conf
   ```

2. Sustituyo `dev tun` por `dev htb0` y agrego estas opciones para conservar mis rutas y mi DNS habituales.

   ```text
   dev htb0
   dev-type tun
   script-security 1
   pull-filter ignore "redirect-gateway"
   pull-filter ignore "redirect-private"
   pull-filter ignore "dhcp-option DNS"
   pull-filter ignore "dns "
   ```

3. Conecto una vez para identificar las redes que HTB enruta por `htb0`. Uso solo esos prefijos, excluyo los de enlace local y compruebo que no se superpongan con mis redes locales.

   ```bash
   sudo systemctl start openvpn-client@htb-starting-point.service
   ip -4 route show dev htb0
   ip -6 route show dev htb0
   ```

4. Creo el directorio con `sudo install -d /etc/htb-vpn` y guardo los prefijos de HTB, uno por línea, en `/etc/htb-vpn/prefixes` y los mismos prefijos en `/etc/htb-vpn/guard.nft`. Las direcciones de abajo son ejemplos de documentación. Si mi perfil carece de rutas IPv6, omito el conjunto `htb6` y su regla.

   ```nftables
   table inet htb_vpn_guard {
       set htb4 {
           type ipv4_addr
           flags interval
           auto-merge
           elements = { 192.0.2.0/24 }
       }
       set htb6 {
           type ipv6_addr
           flags interval
           auto-merge
           elements = { 2001:db8::/64 }
       }
       chain output {
           type filter hook output priority filter; policy accept;
           ip daddr @htb4 oifname != "htb0" counter reject
           ip6 daddr @htb6 oifname != "htb0" counter reject
       }
   }
   ```

5. Valido las reglas, instalo el [servicio de protección](./htb-vpn-guard.service) y hago que OpenVPN dependa de él. Solo habilito la protección al arrancar Kali.

   ```bash
   sudo nft -c -f /etc/htb-vpn/guard.nft
   sudo install -m 644 htb-vpn-guard.service /etc/systemd/system/
   sudo install -d /etc/systemd/system/openvpn-client@htb-starting-point.service.d
   printf '[Unit]\nRequires=htb-vpn-guard.service\nAfter=htb-vpn-guard.service\n' |
       sudo tee /etc/systemd/system/openvpn-client@htb-starting-point.service.d/guard.conf >/dev/null
   sudo systemctl daemon-reload
   sudo systemctl enable --now htb-vpn-guard.service
   sudo install -m 755 htb-vpn /usr/local/bin/htb-vpn
   ```

## Uso

| Comando | Qué compruebo o hago |
| --- | --- |
| `htb-vpn start` | Conecto el perfil de Starting Point. |
| `htb-vpn status` | Compruebo que el túnel y el servicio de protección estén activos. |
| `htb-vpn check "$ip_de_htb"` | Compruebo la ruta para la IP que me asignó HTB. El comando devuelve error sin conexión o si la ruta sale por otra interfaz. |
| `htb-vpn stop` | Desconecto OpenVPN y dejo activa la protección. |
| `sudo nft list table inet htb_vpn_guard` | Compruebo que el kernel conserva las reglas después de desconectar. |

Probé el bloqueo IPv4 e IPv6 en una red aislada. En Kali, también comprobé que la protección sigue cargada con OpenVPN detenido y que la conexión conserva las rutas de Internet y de mi laboratorio local. Si cambio de perfil o servidor y cambian las redes que recibo en `htb0`, reviso los prefijos protegidos.
