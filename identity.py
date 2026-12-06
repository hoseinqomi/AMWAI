class Identity:
    def __init__(self, username):
        self.username = username.strip()

    def valid(self):
        return 1 <= len(self.username) <= 32