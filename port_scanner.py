import socket

def scan_ports(host):

    ports = range(20, 1025)  # better scan range
    open_ports = []

    try:
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)

            result = sock.connect_ex((host, port))

            if result == 0:
                open_ports.append(port)

            sock.close()

    except Exception as e:
        print(f"Port scanning error: {e}")

    return open_ports