import random

class StatelessRouting:

    def __init__(self):

        self.servers = [
            "Server_A",
            "Server_B",
            "Server_C"
        ]

    def assign_server(self, user_id):

        return random.choice(self.servers)