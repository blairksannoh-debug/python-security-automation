
import socket
from datetime import datetime

# Configure the server address and port
HOST = "127.0.0.1"
PORT = 5000


def main():
    print(f"Timestamp: {datetime.now()}")

    try:
        # Create a TCP client socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:

            # Set a connection timeout
            client.settimeout(5)

            # Connect to the server
            client.connect((HOST, PORT))
            print(f"Connected to server at {HOST}:{PORT}")

            # Send a message to the server
            message = "Hello from the client!"
            client.sendall(message.encode("utf-8"))
            print(f"Message sent: {message}")

            # Receive the server's response
            response = client.recv(4096)
            print(f"Server response: {response.decode('utf-8')}")

        print("Disconnected successfully.")

    except ConnectionRefusedError:
        print("Error: Server is not running.")

    except TimeoutError:
        print("Error: Connection timed out.")

    except OSError as error:
        print(f"Socket error: {error}")


if __name__ == "__main__":
    main()
