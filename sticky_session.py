class StickySession:

    def __init__(self):

        self.session_map = {}

        self.servers = [
            "Server_A",
            "Server_B",
            "Server_C"
        ]

        self.next_server = 0

    def assign_server(self, user_id):

        if user_id not in self.session_map:

            server = self.servers[self.next_server]

            self.session_map[user_id] = server

            self.next_server = (
                self.next_server + 1
            ) % len(self.servers)

        return self.session_map[user_id]