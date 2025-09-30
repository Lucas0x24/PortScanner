# PortScanner

A simple TCP port scanner written in Python. It iterates over a range of
port numbers and reports which ones respond on the target host.

## Installation

This script has no external dependencies.

## Usage

```bash
python port_scanner.py --host 192.168.1.1 --start 1 --end 1024
```

Replace `192.168.1.1` with your target host. Specify a different port
range using `--start` and `--end`. Only scan networks you own or have
permission to test.
