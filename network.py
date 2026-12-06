
import json
import socket
import threading


HOST = "0.0.0.0"
PORT = 5000

members = set()


def send_packet(sock, data):
    packet = json.dumps(data, ensure_ascii=False) + "\n"
    sock.sendall(packet.encode("utf-8"))


def receive_packet(reader):
    line = reader.readline()

    if not line:
        return None

    return json.loads(line)


def chat(sock, username, reader, remote_username):
    members.add(username)
    members.add(remote_username)

    running = threading.Event()
    running.set()

    print("\n--- AMWAI MEMBERS ---")

    for member in sorted(members):
        print(f"- {member}")

    def receive_messages():
        try:
            while running.is_set():
                data = receive_packet(reader)

                if data is None or data.get("type") == "quit":
                    print("\n[Peer disconnected]")
                    break

                if data.get("type") == "message":
                    print(f"\n[{data['username']}] {data['text']}")
                    print("> ", end="", flush=True)

        except (OSError, ValueError, json.JSONDecodeError):
            if running.is_set():
                print("\n[Connection error]")

        finally:
            running.clear()

    receiver = threading.Thread(
        target=receive_messages,
        daemon=True
    )
    receiver.start()

    print("\nConnected. Start messaging!")
    print("Type /members to view members.")
    print("Type /exit to leave.\n")

    try:
        while running.is_set():
            message = input("> ").strip()

            if message == "/members":
                print("\n--- MEMBERS ---")
                for member in sorted(members):
                    print(f"- {member}")
                continue

            if message == "/exit":
                send_packet(sock, {"type": "quit"})
                break

            if message:
                send_packet(sock, {
                    "type": "message",
                    "username": username,
                    "text": message
                })

    except (OSError, EOFError, KeyboardInterrupt):
        pass

    finally:
        running.clear()

        try:
            sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass

        sock.close()
