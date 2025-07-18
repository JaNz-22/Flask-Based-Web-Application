import json
import random
import time
from app.door_data import doors_per_floor  # Reuse shared data

clients = []

def register_sockets(ws_server):
    @ws_server.route('/ws')
    def socket(ws):
        clients.append(ws)
        try:
            while not ws.closed:
                time.sleep(5)

                floor = str(random.randint(1, 4))
                door_list = doors_per_floor.get(floor, [])
                if not door_list:
                    continue

                door_id = random.choice(door_list)
                status = random.choice(["open", "closed", "locked", "alert"])
                
                message = json.dumps({
                    'door_id': door_id,
                    'status': status,
                    'floor': floor
                })

                for client in list(clients):
                    if not client.closed:
                        try:
                            client.send(message)
                        except Exception as e:
                            print(f"Error sending message: {e}")
                            clients.remove(client)
                    else:
                        clients.remove(client)
        finally:
            if ws in clients:
                clients.remove(ws)