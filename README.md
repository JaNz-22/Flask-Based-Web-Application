# Autumn Flask Web Application

## Overview

Autumn is a Flask-based web application designed for learning and applying Flask, Bootstrap and CSS.

## Features

- Log in and sign up forms
- Personalized welcome greetings
- Navigation bars
- Toggle dark mode
- Basic dashboard design
- Switchable floor maps
- Interactive floor maps: Clickable transparent door buttons and door path ID's display

## Structure

```
One_Autumn_Leaf/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── routes.py
│   ├── forms.py
│   ├── static/
│   │   ├── 1st_floor_ASTI.svg
│   │   ├── 2nd_Floor_ASTI.svg
│   │   ├── 3rd_Floor_ASTI.svg
│   │   ├── 4th_floor_UP.svg
│   │   └── logo.png
│   └── templates/
│       ├── index.html
│       ├── base.html
│       ├── home.html
│       ├── login.html
│       ├── signup.html
│       ├── dashboard.html
│       ├── about.html
│       └── contact.html
├── .env
├── Autumn.py
├── LICENSE
└── README.md
```

## Setup Instructions

### 1.Clone repository

```
git clone https://192.168.7.181/gitea/Internship/dashboard_components.git
```

### 2. Create and activate the virtual environment

```
python3 -m venv venv ~ source venv/bin/activate
```

### 3. Install package

```
pip install -r requirements
```

### 4. Set up environment variables:

- Create an .env file in the project root directory: ```
FLASK_APP=app```and```SECRET_KEY=your-secret-key```

### 5. Run the flask application

```
flask run
```

## Usage

- Visit ```http://127.0.0.1:5000``` or ```http://127.0.0.1:5000/index``` in your browser.
- Log in or Sign up.
- Navigate throughout the Home page, Maps, and other pages.

## Important Notes

- Logout button is at the upper right corner. It simply returns you to the login and signup page.
- Login and Signup bubble are simply storing the provided username that will be shown in the home page.