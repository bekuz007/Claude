#!/usr/bin/env python3
"""IPv4 and IPv6 Subnetting Calculator"""

import ipaddress
import sys


def format_ipv4_info(network: ipaddress.IPv4Network, host_ip: ipaddress.IPv4Address) -> None:
    first_host = network.network_address + 1 if network.num_addresses > 2 else None
    last_host = network.broadcast_address - 1 if network.num_addresses > 2 else None

    print("\n" + "=" * 55)
    print("  IPv4 Subnetting Information")
    print("=" * 55)
    print(f"  IP Address        : {host_ip}")
    print(f"  Network Address   : {network.network_address}")
    print(f"  Broadcast Address : {network.broadcast_address}")
    print(f"  Subnet Mask       : {network.netmask}")
    print(f"  Wildcard Mask     : {network.hostmask}")
    print(f"  Prefix Length     : /{network.prefixlen}")
    print(f"  First Host        : {first_host if first_host else 'N/A'}")
    print(f"  Last Host         : {last_host if last_host else 'N/A'}")
    print(f"  Total IPs         : {network.num_addresses}")
    print(f"  Usable Hosts      : {max(0, network.num_addresses - 2)}")
    print(f"  Network Class     : {get_ipv4_class(host_ip)}")
    print(f"  IP in binary      : {ip_to_binary_v4(host_ip)}")
    print(f"  Subnet Mask bin   : {ip_to_binary_v4(network.netmask)}")
    print("=" * 55)


def format_ipv6_info(network: ipaddress.IPv6Network, host_ip: ipaddress.IPv6Address) -> None:
    first_host = network.network_address + 1 if network.num_addresses > 1 else network.network_address
    last_host = ipaddress.IPv6Address(int(network.broadcast_address) - 1) if network.num_addresses > 1 else network.broadcast_address

    print("\n" + "=" * 65)
    print("  IPv6 Subnetting Information")
    print("=" * 65)
    print(f"  IP Address        : {host_ip}")
    print(f"  Full Address      : {host_ip.exploded}")
    print(f"  Network Address   : {network.network_address}")
    print(f"  Prefix Length     : /{network.prefixlen}")
    print(f"  First Host        : {first_host if first_host else 'N/A'}")
    print(f"  Last Host         : {last_host if last_host else 'N/A'}")
    print(f"  Total Addresses   : {network.num_addresses:,}")
    print(f"  Address Type      : {get_ipv6_type(host_ip)}")
    print(f"  Compressed        : {host_ip.compressed}")
    print("=" * 65)


def get_ipv4_class(ip: ipaddress.IPv4Address) -> str:
    first_octet = int(str(ip).split(".")[0])
    if first_octet < 128:
        return "A"
    elif first_octet < 192:
        return "B"
    elif first_octet < 224:
        return "C"
    elif first_octet < 240:
        return "D (Multicast)"
    else:
        return "E (Reserved)"


def get_ipv6_type(ip: ipaddress.IPv6Address) -> str:
    if ip.is_loopback:
        return "Loopback"
    elif ip.is_link_local:
        return "Link-Local"
    elif ip.is_site_local:
        return "Site-Local"
    elif ip.is_multicast:
        return "Multicast"
    elif ip.is_global:
        return "Global Unicast"
    elif ip.is_private:
        return "Private"
    else:
        return "Unknown"


def ip_to_binary_v4(ip: ipaddress.IPv4Address) -> str:
    octets = str(ip).split(".")
    return ".".join(f"{int(o):08b}" for o in octets)


def parse_input(user_input: str):
    user_input = user_input.strip()

    if "/" not in user_input:
        print("Fehler: Bitte Präfix angeben, z.B. 192.168.1.0/24 oder 2001:db8::/32")
        return None, None

    try:
        ip_str, prefix_str = user_input.rsplit("/", 1)
        ip_str = ip_str.strip()
        prefix = int(prefix_str.strip())

        try:
            host_ip = ipaddress.IPv4Address(ip_str)
            network = ipaddress.IPv4Network(f"{ip_str}/{prefix}", strict=False)
            return host_ip, network
        except ipaddress.AddressValueError:
            pass

        try:
            host_ip = ipaddress.IPv6Address(ip_str)
            network = ipaddress.IPv6Network(f"{ip_str}/{prefix}", strict=False)
            return host_ip, network
        except ipaddress.AddressValueError:
            pass

        print(f"Fehler: '{ip_str}' ist keine gültige IPv4- oder IPv6-Adresse.")
        return None, None

    except ValueError as e:
        print(f"Fehler: Ungültige Eingabe - {e}")
        return None, None


def show_help():
    print("""
Subnetting Rechner - Beispiele:
  IPv4: 192.168.1.0/24
  IPv4: 10.0.0.1/8
  IPv4: 172.16.0.0/16
  IPv6: 2001:db8::/32
  IPv6: fe80::1/64
  IPv6: ::1/128

Befehle:
  help    - Diese Hilfe anzeigen
  exit    - Programm beenden
""")


def main():
    print("\n" + "#" * 55)
    print("#    IPv4 & IPv6 Subnetting Rechner                  #")
    print("#    Eingabe: IP-Adresse/Präfix  (z.B. 10.0.0.1/24)  #")
    print("#    'help' für Beispiele | 'exit' zum Beenden        #")
    print("#" * 55)

    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        host_ip, network = parse_input(query)
        if host_ip and network:
            if isinstance(network, ipaddress.IPv4Network):
                format_ipv4_info(network, host_ip)
            else:
                format_ipv6_info(network, host_ip)
        return

    while True:
        try:
            user_input = input("\nEingabe> ").strip()

            if not user_input:
                continue
            if user_input.lower() in ("exit", "quit", "q"):
                print("Auf Wiedersehen!")
                break
            if user_input.lower() == "help":
                show_help()
                continue

            host_ip, network = parse_input(user_input)
            if host_ip and network:
                if isinstance(network, ipaddress.IPv4Network):
                    format_ipv4_info(network, host_ip)
                else:
                    format_ipv6_info(network, host_ip)

        except KeyboardInterrupt:
            print("\nAuf Wiedersehen!")
            break
        except EOFError:
            break


if __name__ == "__main__":
    main()
