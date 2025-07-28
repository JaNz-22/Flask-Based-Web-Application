# One Autumn Leaf - Interactive Floor Map Dashboard

## Overview

Autumn is a comprehensive Flask-based web application featuring real-time interactive floor maps, user authentication, and WebSocket communication. The application provides a dashboard for monitoring and interacting with building floor plans, complete with clickable door elements and real-time updates.

## Features

- **User Authentication System**
  - Secure login and signup with password hashing (Argon2)
  - Role-based access control (admin, viewer, moderator)
  - User session management
  - Account activation/deactivation

- **Interactive Floor Maps**
  - Multiple floor plans (1st-4th floors)
  - Clickable door elements with real-time status updates
  - SVG-based interactive maps
  - Door path ID display and tracking

- **Real-time Communication**
  - WebSocket support via Flask-SocketIO
  - Real-time door status updates
  - Live user interaction tracking

- **Dashboard Features**
  - Personalized welcome greetings
  - Navigation bars with role-based access
  - Dark mode toggle
  - Analytics page
  - Contact and about pages

- **Database Integration**
  - MongoDB for user and application data storage
  - User management system
  - Door data tracking

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: MongoDB
- **Real-time**: Flask-SocketIO with WebSocket support
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap
- **Authentication**: Argon2 password hashing
- **Deployment**: Gunicorn with Gevent WebSocket worker

## Project Structure

```bash
One_Autumn_Leaf/
├── app/
│   ├── __init__.py              # Flask app initialization
│   ├── config.py                # Configuration management
│   ├── routes.py                # HTTP route handlers
│   ├── forms.py                 # WTForms for user input
│   ├── db.py                    # Database connection and models
│   ├── door_data.py             # Door data management
│   ├── sockets.py               # Socket event handlers
│   ├── ws.py                    # WebSocket setup
│   ├── init_db.py               # Database initialization
│   ├── static/
│   │   ├── dist/                # SVG floor maps
│   │   │   ├── 1st_Floor_Asti.svg
│   │   │   ├── 2nd_Floor_Asti.svg
│   │   │   ├── 3rd_Floor_Asti.svg
│   │   │   └── 4th_Floor_NEC.svg
│   │   ├── images/              # PNG floor map images
│   │   ├── style.css            # Custom styles
│   │   ├── main.js              # Frontend JavaScript
│   │   └── logo.png
│   └── templates/
│       ├── base.html            # Base template
│       ├── index.html           # Landing page
│       ├── login.html           # Login form
│       ├── signup.html          # Registration form
│       ├── home.html            # User dashboard
│       ├── dashboard.html       # Main dashboard
│       ├── analytics.html       # Analytics page
│       ├── about.html           # About page
│       └── contact.html         # Contact page
├── .env                         # Environment variables
├── Autumn.py                    # Application entry point
├── manage.py                    # User management CLI
├── admin.py                     # Admin utilities
├── requirements.txt             # Python dependencies
├── package.json                 # Node.js dependencies (optional)
├── Procfile                     # Deployment configuration
├── LICENSE
└── README.md
```

## Prerequisites

Before setting up the application, ensure you have the following installed:

- **Python 3.8+** (tested with Python 3.12)
- **MongoDB** (local installation or MongoDB Atlas)
- **Node.js** (optional, for additional tooling)
- **Git** (for cloning the repository)

### MongoDB Installation

#### Ubuntu/Debian:

```bash
# Import MongoDB public GPG key
wget -qO - https://www.mongodb.org/static/pgp/server-7.0.asc | sudo apt-key add -

# Add MongoDB repository
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/7.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list

# Update package list and install
sudo apt-get update
sudo apt-get install -y mongodb-org

# Start MongoDB service
sudo systemctl start mongod
sudo systemctl enable mongod
```

#### Windows:

Download and install from [MongoDB Official Website](https://www.mongodb.com/try/download/community)

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://192.168.7.181/gitea/Internship/dashboard_components.git
cd One_Autumn_Leaf
```

### 2. Create and Activate Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Required Python packages:**

- `Flask` - Web framework
- `python-dotenv` - Environment variable management
- `Flask-Sockets` - WebSocket support
- `gunicorn` - WSGI HTTP Server
- `gevent-websocket` - WebSocket support for Gunicorn
- `gevent` - Asynchronous networking library
- `pymongo` - MongoDB driver for Python

### 4. Install Node.js Dependencies (Optional)

If you plan to use additional Node.js tooling:

```bash
npm install
```

### 5. Environment Configuration

Create a `.env` file in the project root directory:

```bash
cp .env.example .env  # If example exists, or create manually
```

**Required environment variables in `.env`:**

```env
# Flask Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production-min-32-chars
FLASK_DEBUG=true

# MongoDB Configuration
MONGODB_URI=mongodb://localhost:27017/autumn_leaf_db

# Optional SocketIO Configuration (for scaling)
# SOCKETIO_MESSAGE_QUEUE=redis://localhost:6379/0
```

**Important Security Notes:**

- Generate a strong SECRET_KEY (minimum 32 characters)
- Use a secure random string generator for production
- Never commit your actual `.env` file to version control

### 6. Database Setup

#### Start MongoDB Service

```bash
# Ubuntu/Debian
sudo systemctl start mongod

# macOS
brew services start mongodb/brew/mongodb-community

# Windows - MongoDB should start automatically after installation
```

#### Initialize Database (Optional)

The application will create necessary collections automatically. For manual setup:

```bash
python app/init_db.py
```

### 7. Run the Application

#### Development Mode

```bash
python Autumn.py
```

The application will be available at: `http://127.0.0.1:5000`

#### Production Mode (using Gunicorn)

```bash
gunicorn -k geventwebsocket.gunicorn.workers.GeventWebSocketWorker -w 1 Autumn:app
```

## User Management

The application includes a command-line user management system:

### List All Users

```bash
python manage.py list
```

### Create New User

```bash
python manage.py create --username newuser --email user@example.com --role viewer
```

### Change User Role

```bash
python manage.py role --username existinguser --role admin
```

### Activate/Deactivate User

```bash
python manage.py activate --username username
python manage.py deactivate --username username
```

**Available Roles:**

- `admin` - Full access to all features
- `viewer` - Read-only access
- `moderator` - Limited administrative access

## Usage Guide

### First Time Setup

1. **Start the Application**: Run `python Autumn.py`
2. **Access the Application**: Navigate to `http://127.0.0.1:5000`
3. **Create Account**: Use the signup form to create your first user account
4. **Login**: Use your credentials to access the dashboard

### Navigation

- **Home Page**: Main dashboard with floor map selection
- **Interactive Maps**: Click on floor buttons to switch between different floors
- **Door Interaction**: Click on door elements to view status and information
- **User Menu**: Access logout and user settings from the top-right corner
- **Dark Mode**: Toggle dark/light theme using the theme switcher

### WebSocket Features

The application supports real-time updates:

- Door status changes are broadcast to all connected users
- User interactions are tracked and displayed in real-time
- Connection status is shown in the interface

## API Endpoints

### Authentication

- `GET /` - Landing page
- `GET /login` - Login form
- `POST /login` - Process login
- `GET /signup` - Registration form
- `POST /signup` - Process registration
- `GET /logout` - Logout user

### Dashboard

- `GET /home` - User dashboard
- `GET /dashboard` - Main application dashboard
- `GET /analytics` - Analytics page
- `GET /about` - About page
- `GET /contact` - Contact page

### WebSocket Events

- `connect` - User connection
- `disconnect` - User disconnection
- `door_click` - Door interaction event
- `status_update` - Real-time status updates

## Configuration Options

### Flask Configuration

- `SECRET_KEY` - Required for session security
- `FLASK_DEBUG` - Enable/disable debug mode
- `MONGODB_URI` - MongoDB connection string

### SocketIO Configuration

- `SOCKETIO_MESSAGE_QUEUE` - Optional Redis queue for scaling
- `async_mode` - Set to 'threading' for Python 3.12 compatibility

## Deployment

### Local Development

```bash
python Autumn.py
```

### Production Deployment

#### Using Gunicorn

```bash
gunicorn -k geventwebsocket.gunicorn.workers.GeventWebSocketWorker -w 1 -b 0.0.0.0:5000 Autumn:app
```

#### Using Docker (if Dockerfile exists)

```bash
docker build -t autumn-leaf .
docker run -p 5000:5000 autumn-leaf
```

#### Environment Variables for Production

```env
SECRET_KEY=your-production-secret-key-very-long-and-secure
FLASK_DEBUG=false
MONGODB_URI=mongodb://your-production-mongodb-uri
```

## Troubleshooting

### Common Issues

1. **MongoDB Connection Error**
   - Ensure MongoDB is running: `sudo systemctl status mongod`
   - Check MONGODB_URI in `.env` file
   - Verify MongoDB is accessible on the specified port

2. **WebSocket Connection Issues**
   - Ensure gevent-websocket is installed
   - Check firewall settings for WebSocket connections
   - Verify SocketIO configuration

3. **Import Errors**
   - Activate virtual environment: `source venv/bin/activate`
   - Install all requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Static Files Not Loading**
   - Verify static files exist in `app/static/`
   - Check file permissions
   - Clear browser cache

### Debug Mode

Enable debug mode for detailed error messages:

```env
FLASK_DEBUG=true
```

### Logs

Check application logs for detailed error information:

```bash
tail -f /var/log/mongodb/mongod.log  # MongoDB logs
python Autumn.py 2>&1 | tee app.log  # Application logs
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit your changes: `git commit -am 'Add new feature'`
5. Push to the branch: `git push origin feature-name`
6. Submit a pull request

## Security Considerations

- Always use strong SECRET_KEY in production
- Keep MongoDB secured with authentication
- Use HTTPS in production environments
- Regularly update dependencies for security patches
- Implement proper input validation and sanitization

## License

This project is licensed under the terms specified in the LICENSE file.

## Support

For issues and questions:

1. Check the troubleshooting section above
2. Review the application logs
3. Create an issue in the project repository
4. Contact the development team

## Version History

- **v1.0.0** - Initial release with basic authentication and floor maps
- **v1.1.0** - Added WebSocket support and real-time updates
- **v1.2.0** - Enhanced user management and role-based access control.