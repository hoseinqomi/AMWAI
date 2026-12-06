from amwai.identity import Identity


class Peer:

    def __init__(self, username):
        self.identity = Identity(username)
        self.connected = False

    def start(self):
        print(self.identity.display())
        print("Peer initialized.")