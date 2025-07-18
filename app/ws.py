import json
import random
import time
from threading import Thread, Event
from app import socketio
from app.door_data import doors_per_floor  # ✅ Reuse shared data

# Track background thread and stop signal
thread = None
thread_stop_event = Event()

def background_thread():
    """
    Background thread that emits door status updates every 5 seconds.
    """
    while not thread_stop_event.is_set():
        time.sleep(5)
        floor = str(random.randint(1, 4))

        door_list = doors_per_floor.get(floor, [])
        if not door_list:
            continue

        door_id = random.choice(door_list)
        status = random.choice(["open", "closed", "locked", "alert"])

        message_data = {
            'door_id': door_id,
            'status': status,
            'floor': floor
        }

        socketio.emit('door_update', message_data, namespace='/ws')

@socketio.on('connect', namespace='/ws')
def handle_connect():
    global thread
    if thread is None:
        thread = socketio.start_background_task(background_thread)
    print('Client connected')

@socketio.on('disconnect', namespace='/ws')
def handle_disconnect():
    print('Client disconnected')
    # Optional: stop thread when all clients are disconnected
    # (Requires extra tracking if you want to scale it)
