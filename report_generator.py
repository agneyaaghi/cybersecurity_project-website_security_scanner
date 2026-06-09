from datetime import datetime

def generate_report(url, headers, ports):

    with open("security_report.txt", "w") as report:

        report.write("WEBSITE SECURITY REPORT\n")
        report.write("=" * 50 + "\n\n")

        report.write(f"Target: {url}\n")
        report.write(f"Date: {datetime.now()}\n\n")

        report.write("SECURITY HEADERS\n")
        report.write("-" * 30 + "\n")

        for header, status in headers.items():
            report.write(f"{header}: {status}\n")

        report.write("\nOPEN PORTS\n")
        report.write("-" * 30 + "\n")

        if ports:
            for port in ports:
                report.write(f"Port {port} Open\n")
        else:
            report.write("No open ports found\n")

        # Summary
        missing = [h for h, v in headers.items() if "Missing" in v]

        report.write("\nSUMMARY\n")
        report.write("-" * 30 + "\n")
        report.write(f"Total Issues: {len(missing)}\n")

    print("\nReport saved as security_report.txt")