import socket

target = "127.0.0.1"  # your own machine only
common_ports = [22, 80, 135, 443, 445, 3389, 8080]

print(f"Scanning {target}...")

for port in common_ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((target, port))
    sock.close()

    if result == 0:
        print(f"[+] Port {port} is OPEN")
    else:
        print(f"[-] Port {port} is closed")
