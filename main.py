from amwai.peer import Peer


def main():
    print("AMWAI")
    print("--------------------")

    username = input("Enter username: ").strip()

    if not username:
        print("Invalid username.")
        return

    peer = Peer(username)
    peer.start()


if __name__ == "__main__":
    main()