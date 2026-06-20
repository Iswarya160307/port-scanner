import socket
import sys

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except socket.gaierror:
        print(f"Hostname {host} could not be resolved")
        return False
    except socket.error:
        print(f"Could not connect to {host}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python port_scanner.py <hostname/IP> [start_port] [end_port]")
        print("Example: python port_scanner.py localhost 20 80")
        sys.exit()

    host = sys.argv[1]
    start_port = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end_port = int(sys.argv[3]) if len(sys.argv) > 3 else 65535

    print(f"Scanning {host} for open ports from {start_port} to {end_port}...")
    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(host, port):
            print(f"Port {port} is OPEN")
            open_ports.append(port)

    print(f"\nTotal open ports found: {len(open_ports)}")
    if open_ports:
        print(f"Open ports: {open_ports}")