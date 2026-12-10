#!/usr/bin/env python3
import argparse
import getpass
import ipaddress
import os
import re
import warnings


def main():
    parser = argparse.ArgumentParser(description="Abre Wireshark con filtros para grabar una práctica.")
    parser.add_argument("interfaz", help="interfaz de Kali que quiero capturar")
    parser.add_argument("mac", help="MAC del adaptador VMware del anfitrión")
    parser.add_argument("ips", nargs="*", help="direcciones IPv4 o IPv6 del mismo adaptador")
    args = parser.parse_args()

    mac = args.mac.replace("-", ":").lower()
    if not re.fullmatch(r"(?:[0-9a-f]{2}:){5}[0-9a-f]{2}", mac):
        parser.error("la MAC debe tener seis octetos separados por dos puntos o guiones")
    try:
        ips = [ipaddress.ip_address(text) for text in args.ips]
    except ValueError:
        parser.error("cada dirección debe ser una IPv4 o IPv6 válida")
    if any(getattr(ip, "scope_id", None) is not None for ip in ips):
        parser.error("indico las direcciones IPv6 sin el sufijo de zona %")

    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        try:
            name = getpass.getpass("Nombre del equipo que quiero ocultar (Enter para omitir): ")
        except (getpass.GetPassWarning, EOFError):
            parser.error("ejecuto el script desde una terminal interactiva")

    capture = " and ".join([f"not ether host {mac}", *(f"not host {ip}" for ip in ips)])
    matches = [f"eth.addr == {mac}"]
    for ip in ips:
        field = "ip.addr" if ip.version == 4 else "ipv6.addr"
        matches.append(f"{field} == {ip}")
    if name:
        alternatives = [
            "".join(f"\\x{byte:02x}" for byte in name.encode(encoding))
            for encoding in ("utf-8", "utf-16-le", "utf-16-be")
        ]
        pattern = "(?i)(?:" + "|".join(alternatives) + ")"
        matches.append(f'frame matches r"{pattern}"')
    display = "not (" + " or ".join(matches) + ")"

    command = [
        "wireshark",
        "-o", "nameres.mac_name:FALSE",
        "-o", "nameres.network_name:FALSE",
        "-o", "nameres.dns_pkt_addr_resolution:FALSE",
        "-f", capture,
        "-Y", display,
        "-i", args.interfaz,
        "-k",
    ]
    try:
        os.execvp(command[0], command)
    except FileNotFoundError:
        parser.exit(1, "Necesito tener Wireshark instalado y disponible en PATH.\n")


if __name__ == "__main__":
    main()
