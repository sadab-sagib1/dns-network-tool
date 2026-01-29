# Simple DNS Tool
# Usage: python dns_tool.py google.com

import socket
import sys


# Get IP addresses from a domain name
def get_ips(domain):
    try:
        results = socket.getaddrinfo(domain, None)
    except socket.gaierror:
        return []

    ips = set()
    for info in results:
        ip = info[4][0]
        ips.add(ip)

    return ips


# Try reverse DNS (IP -> hostname)
def reverse_dns(ip):
    try:
        name, _, _ = socket.gethostbyaddr(ip)
        return name
    except:
        return "Not found"


# Simple port check (can we connect or not?)
def check_port(ip, port):
    try:
        socket.create_connection((ip, port), timeout=2).close()
        return True
    except:
        return False


# Program starts here
def main():
    # Check if user gave a domain
    if len(sys.argv) != 2:
        print("Usage: python dns_tool.py google.com")
        return

    domain = sys.argv[1]
    print("\nDNS Tool")
    print("--------")
    print("Domain:", domain)

    ips = get_ips(domain)
    if not ips:
        print("Could not resolve domain.")
        return

    for ip in ips:
        print("\nIP Address:", ip)
        print("Reverse DNS:", reverse_dns(ip))

        # Only test common web ports
        print("Port 80 (HTTP): ", "Yes" if check_port(ip, 80) else "No")
        print("Port 443 (HTTPS):", "Yes" if check_port(ip, 443) else "No")

    print("\nDone.")


if __name__ == "__main__":
    main()