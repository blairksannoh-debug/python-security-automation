
import socket
from datetime import datetime

# Configure the server address and port
HOST = "127.0.0.1"
PORT = 5000


def main():
    try:
        # Create a TCP socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:

            # Assign the IP address and port
            server.bind((HOST, PORT))

            # Listen for incoming connections
            server.listen(1)

            print(f"Timestamp: {datetime.now()}")
            print(f"Server listening on {HOST}:{PORT}")

            # Accept a client connection
            connection, address = server.accept()

            with connection:
                print(f"Client connected: {address}")

                # Receive a message from the client
                data = connection.recv(4096)

                if data:
                    message = data.decode("utf-8")
                    print(f"Message received: {message}")

                    # Send a response to the client
                    response = f"Server received: {message}"
                    connection.sendall(response.encode("utf-8"))
                    print("Response sent to client.")

            print("Client disconnected successfully.")

    except OSError as error:
        print(f"Socket error: {error}")

    except KeyboardInterrupt:
        print("\nServer stopped by user.")

    finally:
        print("Server shut down.")


if __name__ == "__main__":
    main()
