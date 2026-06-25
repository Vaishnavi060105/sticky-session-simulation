from sticky_session import StickySession
from stateless_routing import StatelessRouting

sticky = StickySession()
stateless = StatelessRouting()

user_id = 101

print("\n===== STICKY SESSION =====")

for i in range(5):

    server = sticky.assign_server(user_id)

    print({
        "user_id": user_id,
        "assigned_server": server
    })

print("\n===== STATELESS ROUTING =====")

for i in range(5):

    server = stateless.assign_server(user_id)

    print({
        "user_id": user_id,
        "assigned_server": server
    })