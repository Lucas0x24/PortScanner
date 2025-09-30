"""
Simple Port Scanner
-------------------
Scans a target host for open TCP ports within a given range. This
implementation uses the built-in `socket` module and is intended
for educational purposes. Scanning networks without permission is
illegal; only scan hosts you own or are authorized to test.

Usage:
    python port_scanner.py --host 192.168.1.1 --start 1 --end 1024
"""

import argparse
import socket


def scan_port(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        try:
            sock.connect((host, port))
            return True
        except (socket.timeout, ConnectionRefusedError, OSError):
            return False


def main():
    parser = argparse.ArgumentParser(description='Simple TCP port scanner')
    parser.add_argument('--host', required=True, help='Target host to scan')
    parser.add_argument('--start', type=int, default=1, help='Start of port range')
    parser.add_argument('--end', type=int, default=1024, help='End of port range (inclusive)')
    args = parser.parse_args()
    host = args.host
    open_ports = []
    print(f'Scanning {host} ports {args.start}-{args.end}...')
    for port in range(args.start, args.end + 1):
        if scan_port(host, port):
            open_ports.append(port)
            print(f'Port {port} is open')
    if not open_ports:
        print('No open ports found in range.')
    else:
        print('Open ports:', ', '.join(str(p) for p in open_ports))


if __name__ == '__main__':
    main()
