# ProxyChains4 + Tor en Kali Linux

Al correr `proxychains4` por primera vez en Kali me fallaba porque trae `socks4 127.0.0.1 9050` por defecto, pero `tor` no viene instalado ni encendido.

## Cómo lo dejé configurado

Instalé Tor y lo deshabilité al arranque para encenderlo solo cuando lo necesito:

```bash
sudo apt install -y tor
sudo systemctl disable tor
sudo systemctl start tor
```

En `/etc/proxychains4.conf` activé `dynamic_chain` (comentando `strict_chain`), dejé `proxy_dns` activo y cambié `[ProxyList]` a:

```text
socks5 	127.0.0.1 9050
```

Para comprobar que salgo por Tor:

```bash
proxychains4 curl -s https://check.torproject.org/api/ip
```
