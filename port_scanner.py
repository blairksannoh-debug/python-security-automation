
import socket
import time
import errno
from datetime import datetime

# Only allow targets authorized by the assignment
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "scanme.nmap.org"]


def scan_ports(host, ports):
    start_time = time.perf_counter()

    print(f"\nScanning target: {host}")
    print(f"Timestamp: {datetime.now()}")

    # Resolve the hostname to an IP address
    try:
        ip = socket.gethostbyname(host)
        print(f"IP address: {ip}")
    except socket.gaierror:
        print("Error: Unable to resolve hostname.")
        return

    # Scan each requested port
    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as scanner:
                scanner.settimeout(1)
                result = scanner.connect_ex((ip, port))

                if result == 0:
                    print(f"Port {port}: OPEN")
                elif result in (errno.ECONNREFUSED, 10061):
                    print(f"Port {port}: CLOSED")
                else:
                    print(f"Port {port}: No connection ({result})")

        except OSError as error:
            print(f"Port {port}: Error - {error}")

        # Delay between scans to avoid excessive traffic
        time.sleep(0.5)

    elapsed = time.perf_counter() - start_time
    print("\nScan completed.")
    print(f"Elapsed time: {elapsed:.2f} seconds")


def main():
    print("Python Security Port Scanner")
    print(f"Timestamp: {datetime.now()}")

    host = input("Enter target host: ").strip().lower()

    # Prevent unauthorized scanning
    if host not in ALLOWED_HOSTS:
        print("Error: Host is not authorized for scanning.")
        return

    try:
        print("1. Scan common ports")
        print("2. Scan custom port range")

        choice = input("Select an option: ")

        if choice == "1":
            ports = [21, 22, 80, 443]

        elif choice == "2":
            start = int(input("Enter starting port: "))
            end = int(input("Enter ending port: "))

            # Validate port numbers
            if not 1 <= start <= end <= 65535:
                print("Error: Invalid port range.")
                return

            if host == "scanme.nmap.org" and end - start + 1 > 20:
                print("Error: Limit remote scans to 20 ports.")
                return

            ports = range(start, end + 1)

        else:
            print("Error: Invalid selection.")
            return

        scan_ports(host, ports)

    except ValueError:
        print("Error: Please enter valid numbers.")

    except KeyboardInterrupt:
        print("\nScan cancelled safely.")


if __name__ == "__main__":
    main()
