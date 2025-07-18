from flask import Flask
from .config import Config
from flask_socketio import SocketIO

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Use 'threading' for Python 3.12 compatibility
socketio = SocketIO(app, async_mode='threading', cors_allowed_origins="*")

# Import routes and WebSocket setup (after app/socketio is initialized)
from app import routes
from app import ws
# REMOVE or COMMENT this next line to avoid circular import
# from app import socketio_server  # <-- causing the circular import