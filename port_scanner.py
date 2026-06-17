#!/usr/bin/env python3
"""
Simple Port Scanner
A basic network reconnaissance tool that scans target hosts for open ports.

Purpose: Educational tool for understanding network communication and port scanning concepts.
Usage: python3 port_scanner.py <target_host> [start_port] [end_port]

Example:
    python3 port_scanner.py localhost
    python3 port_scanner.py 127.0.0.1 1 1000
    python3 port_scanner.py example.com 20 25

Legal Notice:
    Only scan hosts you own or have explicit permission to test.
    Unauthorized port scanning may be illegal in your jurisdiction.
"""

import socket
import sys
import argparse
from datetime import datetime

def scan_port(host, port, timeout=1):
    """
    Attempts to connect to a specific port on the target host.
    
    Args:
        host (str): Target hostname or IP address
        port (int): Port number to scan
        timeout (int): Socket timeout in seconds (default: 1)
    
    Returns:
        bool: True if port is open, False otherwise
    """
    try:
        # Create a socket object (IPv4, TCP)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set timeout to avoid hanging on closed ports
        sock.settimeout(timeout)
        
        # Attempt connection to target:port
        result = sock.connect_ex((host, port))
        
        # Close the socket to free resources
        sock.close()
        
        # Result 0 = successful connection (port is open)
        return result == 0
    
    except socket.gaierror:
        # Invalid hostname
        print(f"ERROR: Cannot resolve hostname '{host}'")
        sys.exit(1)
    except socket.error:
        # Connection error
        print(f"ERROR: Cannot connect to host '{host}'")
        sys.exit(1)

def resolve_hostname(host):
    """
    Resolves a hostname to its IP address.
    
    Args:
        host (str): Hostname or IP address
    
    Returns:
        str: IP address
    """
    try:
        ip = socket.gethostbyname(host)
        return ip
    except socket.gaierror:
        print(f"ERROR: Cannot resolve '{host}'")
        sys.exit(1)

def get_service_name(port):
    """
    Returns the common service name for a port (optional convenience).
    
    Args:
        port (int): Port number
    
    Returns:
        str: Service name or 'Unknown'
    """
    # Dictionary of common ports and their services
    common_services = {
        20: "FTP-DATA",
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        3306: "MySQL",
        3389: "RDP",
        5432: "PostgreSQL",
        5900: "VNC",
        8080: "HTTP-Proxy",
        8443: "HTTPS-Alt",
    }
    return common_services.get(port, "Unknown")

def main():
    """Main function to orchestrate the port scanning process."""
    
    # Command-line argument parser
    parser = argparse.ArgumentParser(
        description="Simple Port Scanner - Scan target host for open ports",
        epilog="Example: python3 port_scanner.py localhost 1 1000"
    )
    parser.add_argument("host", help="Target hostname or IP address")
    parser.add_argument(
        "start_port",
        nargs="?",
        type=int,
        default=1,
        help="Starting port number (default: 1)"
    )
    parser.add_argument(
        "end_port",
        nargs="?",
        type=int,
        default=1024,
        help="Ending port number (default: 1024)"
    )
    
    args = parser.parse_args()
    
    target_host = args.host
    start_port = args.start_port
    end_port = args.end_port
    
    # Validate port range
    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("ERROR: Invalid port range. Ports must be 1-65535")
        sys.exit(1)
    
    # Resolve hostname to IP
    print(f"\n[*] Resolving hostname '{target_host}'...")
    ip_address = resolve_hostname(target_host)
    print(f"[+] Target IP: {ip_address}")
    
    # Print scan header
    print(f"\n[*] Scanning {ip_address} for open ports ({start_port}-{end_port})")
    print(f"[*] Scan started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 60)
    print(f"{'Port':<10} {'Service':<20} {'Status':<15}")
    print("-" * 60)
    
    open_ports = []
    
    # Scan each port in the range
    for port in range(start_port, end_port + 1):
        if scan_port(ip_address, port):
            service = get_service_name(port)
            print(f"{port:<10} {service:<20} OPEN")
            open_ports.append(port)
    
    # Print summary
    print("-" * 60)
    print(f"[*] Scan completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"\n[+] SUMMARY: Found {len(open_ports)} open port(s)")
    
    if open_ports:
        print(f"[+] Open ports: {', '.join(map(str, open_ports))}")
    else:
        print("[!] No open ports found in the specified range")
    
    print()

if __name__ == "__main__":
    main()
