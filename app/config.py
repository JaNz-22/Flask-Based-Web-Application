import os
from dotenv import load_dotenv

# Load environment variables from a .env file if present
basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '..', '.env'))  # Adjusted path for common project structure

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')
    if not SECRET_KEY:
        raise ValueError("❌ SECRET_KEY is not set. Add it to your .env file.")

    MONGODB_URI = os.environ.get('MONGODB_URI')
    if not MONGODB_URI:
        raise ValueError("❌ MONGODB_URI is not set. Add it to your .env file.")

    # Flask-SocketIO specific settings (if needed)
    SOCKETIO_MESSAGE_QUEUE = os.environ.get('SOCKETIO_MESSAGE_QUEUE')  # Optional for scaling
    DEBUG = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
