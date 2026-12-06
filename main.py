
import socket
import sys

from amwai.identity import Identity
from amwai.network import (
    HOST,
    PORT,
    chat,
    send_packet,
    receive_packet
)


def main():
    print("AMWAI")
    print("--------------------")

    username = input("Username: ").strip()
    identity = Identity(username)

    if not identity.valid():
        print("Invalid username.")
        return

    if len(sys.argv) != 2 or sys.argv[1] not in ("server", "client"):
        print("\nUsage:")
        print("python main.py server")
        print("python main.py client")
        return

    role = sys.argv[1]

    if role == "server":
        server = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        server.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

        try:
            server.bind((HOST, PORT))
            server.listen(1)

            print(f"\nWaiting for peers on port {PORT}...")

            conn, address = server.accept()
            reader = conn.makefile("r", encoding="utf-8")

            remote = receive_packet(reader)

            if not remote or remote.get("type") != "hello":
                conn.close()
                return

            send_packet(conn, {
                "type": "hello",
                "username": identity.username
            })

            remote_username = remote["username"]

            print(f"\nConnected to {remote_username}")
            print(f"Address: {address[0]}")

            chat(
                conn,
                identity.username,
                reader,
                remote_username
            )

        except OSError as error:
            print(f"Server error: {error}")

        finally:
            server.close()

    else:
        address = input("Server IP: ").strip()

        client = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        try:
            client.connect((address, PORT))

            reader = client.makefile(
                "r",
                encoding="utf-8"
            )

            send_packet(client, {
                "type": "hello",
                "username": identity.username
            })

            remote = receive_packet(reader)

            if not remote or remote.get("type") != "hello":
                print("Invalid server response.")
                return

            remote_username = remote["username"]

            print(f"\nConnected to {remote_username}")

            chat(
                client,
                identity.username,
                reader,
                remote_username
            )

        except OSError as error:
            print(f"Connection failed: {error}")

        finally:
            client.close()


if __name__ == "__main__":
    main()
