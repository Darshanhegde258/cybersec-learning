# Port Scanner
**A Simple Network Reconnaissance Tool for Educational Purposes**

![Status](https://img.shields.io/badge/status-working-brightgreen) ![Python](https://img.shields.io/badge/python-3.6%2B-blue)

## Overview

A basic port scanner written in Python that demonstrates fundamental network security concepts. This tool connects to a target host and identifies open ports, useful for network reconnaissance and understanding TCP/IP communication.

**Learning Goals:**
- Understanding socket programming in Python
- Network connectivity concepts (TCP handshakes)
- Port scanning methodology
- Error handling and user input validation

## Features

✅ **Core Functionality:**
- Scan ranges of ports on a target host
- Display open ports with common service names
- Resolve hostnames to IP addresses
- Customizable port ranges (1-65535)
- Error handling for invalid inputs

✅ **User-Friendly:**
- Clear command-line interface
- Detailed scan summary
- Colored output for readability
- Help documentation

✅ **Clean Code:**
- Well-commented for learning
- Follows Python best practices
- Modular functions
- Type hints in docstrings

## Installation

### Requirements
- Python 3.6 or higher
- No external dependencies (uses Python stdlib only)

### Setup

```bash
# Clone or download the script
git clone https://github.com/YOUR-USERNAME/cybersec-learning.git
cd cybersec-learning

# Make it executable (Linux/Mac)
chmod +x port_scanner.py

# Or run directly with Python
python3 port_scanner.py
```

## Usage

### Basic Syntax
```bash
python3 port_scanner.py <target> [start_port] [end_port]
```

### Examples

**Scan localhost, ports 1-1024 (default):**
```bash
python3 port_scanner.py localhost
```

**Scan specific host, default range:**
```bash
python3 port_scanner.py 127.0.0.1
python3 port_scanner.py example.com
```

**Scan custom port range:**
```bash
python3 port_scanner.py localhost 20 25
python3 port_scanner.py 192.168.1.1 1 10000
```

**Scan only web ports (HTTP/HTTPS):**
```bash
python3 port_scanner.py example.com 80 80
python3 port_scanner.py example.com 443 443
```

### Sample Output

```
[*] Resolving hostname 'localhost'...
[+] Target IP: 127.0.0.1

[*] Scanning 127.0.0.1 for open ports (1-1024)
[*] Scan started at: 2024-01-15 14:23:45
------------------------------------------------------------
Port       Service              Status         
------------------------------------------------------------
22         SSH                  OPEN
80         HTTP                 OPEN
443        HTTPS-Alt            OPEN
------------------------------------------------------------
[*] Scan completed at: 2024-01-15 14:23:52

[+] SUMMARY: Found 3 open port(s)
[+] Open ports: 22, 80, 443
```

## How It Works

### Technical Explanation

1. **Socket Creation:** Creates a TCP socket to attempt connections
2. **Hostname Resolution:** Converts domain names to IP addresses using `socket.gethostbyname()`
3. **Port Connection:** Attempts to establish a connection on each port
4. **Result Interpretation:** Connection success = open port, timeout/failure = closed port
5. **Service Lookup:** Maps common ports to their typical services

### Code Structure

```
port_scanner.py
├── scan_port()           # Core scanning function
├── resolve_hostname()    # DNS resolution
├── get_service_name()    # Port-to-service mapping
└── main()               # User interface & orchestration
```

## Understanding the Code

### Key Concepts

**Socket Programming:**
```python
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# AF_INET = IPv4, SOCK_STREAM = TCP protocol
```

**Connection Attempt:**
```python
result = sock.connect_ex((host, port))
# Returns 0 if successful, non-zero if failed
```

**Timeout Prevention:**
```python
sock.settimeout(1)  # Exit if no response within 1 second
```

## Security & Legal Considerations

⚠️ **IMPORTANT:**

- **Only scan systems you own or have explicit permission to test**
- Unauthorized port scanning may be:
  - Illegal in many jurisdictions
  - Detected as suspicious activity
  - Triggering security alerts/firewalls

✅ **Safe Testing Targets:**
- Your own machines (localhost)
- Your local network (with permission)
- Dedicated practice platforms (HackTheBox, TryHackMe)
- Bug bounty programs (with explicit authorization)

## Performance Notes

- **Scanning large port ranges (e.g., 1-65535) takes time** — consider limiting to 1-1000
- Timeout is set to 1 second per port (adjust in code if needed)
- Total scan time ≈ (number of ports) × (timeout value)

**Example times:**
- Ports 1-1000: ~15-20 seconds
- Ports 1-10000: ~2-3 minutes
- Ports 1-65535: ~15-20 minutes

## Future Improvements

Ideas for enhancement:
- [ ] Threading/async for faster scanning
- [ ] Detect OS fingerprint from open ports
- [ ] Output to JSON/CSV format
- [ ] Identify running services (banner grabbing)
- [ ] Progress bar for long scans
- [ ] Service version detection

## Learning Resources

- [Python socket module](https://docs.python.org/3/library/socket.html)
- [Network fundamentals](https://www.youtube.com/watch?v=3QhU9jd2IfE)
- [TCP/IP basics](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)
- [Port numbers reference](https://en.wikipedia.org/wiki/List_of_TCP_and_UDP_port_numbers)

## Troubleshooting

**Error: "Cannot resolve hostname"**
- Check if hostname is correct
- Verify internet connection
- Try with IP address instead

**Error: "Permission denied"**
- No special permissions needed for this tool
- Check if running on correct system
- Verify Python path

**Scan seems slow**
- Reduce port range (1-1024 is typical)
- Adjust timeout value in code (currently 1 second)
- Use threading for faster scans (future enhancement)

**No ports found**
- Some firewalls block scans
- Target may not have services running
- Try scanning localhost first to test functionality

## Author & License

Created as an educational security project.

**License:** MIT (feel free to use, modify, share)

---

**Made for:** Cybersecurity internship preparation | **Category:** Network Reconnaissance
