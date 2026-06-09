from header_checker import check_headers
from port_scanner import scan_ports
from report_generator import generate_report
from urllib.parse import urlparse

print("=" * 50)
print("Website Security Scanner")
print("=" * 50)

url = input("Enter URL: ")

# Run header check
headers = check_headers(url)

# Extract hostname safely
hostname = urlparse(url).hostname

if hostname is None:
    print("Invalid URL format")
    exit()

# Run port scan
ports = scan_ports(hostname)

# Display results
print("\nSecurity Headers")
print("-" * 30)

for header, status in headers.items():
    print(f"{header}: {status}")

print("\nOpen Ports")
print("-" * 30)

if ports:
    for port in ports:
        print(f"Port {port} Open")
else:
    print("No open ports found")

# Generate report
generate_report(url, headers, ports)