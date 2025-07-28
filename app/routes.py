from datetime import datetime
from flask import render_template, flash, redirect, url_for, session, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import datetime
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from collections import Counter
from app import app
from app.forms import LoginForm, RegistrationForm
from app.db import db
from app.door_data import floor_map_files, doors_per_floor, door_statuses

ph = PasswordHasher()

# Load doors from database on startup
def load_doors_from_db():
    try:
        # Clear existing in-memory door data
        for floor in doors_per_floor:
            doors_per_floor[floor] = []
        door_statuses.clear()
        
        # Load doors from database
        doors = db.doors_collection.find({})
        for door in doors:
            door_id = door.get('door_id')
            floor = door.get('floor')
            status = door.get('door_status')
            
            # Add to in-memory dictionaries
            if floor not in doors_per_floor:
                doors_per_floor[floor] = []
            doors_per_floor[floor].append(door_id)
            door_statuses[door_id] = status
            
        print(f"Loaded {db.doors_collection.count_documents({})} doors from database")
    except Exception as e:
        print(f"Error loading doors from database: {e}")

# Call this function when the app starts
load_doors_from_db()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            # Check if this is an API request
            if request.path.startswith('/api/'):
                return jsonify({'success': False, 'error': 'Authentication required'}), 401
            return redirect(url_for('login', next=request.url))
        
        user = db.users.find_one({"username": session.get('username')})
        if not user or user.get('role', 'viewer') != 'admin':
            # Check if this is an API request
            if request.path.startswith('/api/'):
                return jsonify({'success': False, 'error': 'Admin access required'}), 403
            flash('Admin access required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

def get_user_role():
    """Get the current user's role"""
    if not session.get('logged_in'):
        return None
    user = db.users.find_one({"username": session.get('username')})
    return user.get('role', 'viewer') if user else None

@app.route('/')
def home():
    if not session.get('logged_in'):
        return render_template('home.html')
    return redirect(url_for('index'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = db.users.find_one({"username": form.username.data})
        if user:
            try:
                ph.verify(user['password'], form.password.data)
                session['logged_in'] = True
                session['username'] = user['username']
                session['role'] = user.get('role', 'viewer')
                
                # Update last login
                db.users.update_one(
                    {"username": user['username']},
                    {"$set": {"last_login": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}}
                )
                
                flash(f'Welcome back, {user["username"]}!', 'success')
                return redirect(request.args.get('next') or url_for('index'))
            except VerifyMismatchError:
                flash('Incorrect password.', 'danger')
        else:
            flash('Username not found.', 'danger')
    return render_template('login.html', title='Sign In', form=form)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    form = RegistrationForm()
    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        password = form.password.data

        if db.users.find_one({"email": email}):
            flash('User with this email already exists.', 'warning')
            return render_template('signup.html', title='Sign Up', form=form)

        hashed_password = ph.hash(password)
        user = {
            "username": username,
            "email": email,
            "password": hashed_password,
            "role": "viewer",  # Default role for new users
            "active": True,
            "createdAt": datetime.utcnow(),
            "last_login": None
        }
        db.users.insert_one(user)
        flash(f'Account created for {username}!', 'success')
        session['logged_in'] = True
        session['username'] = username
        session['role'] = 'viewer'
        return redirect(url_for('index'))
    return render_template('signup.html', title='Sign Up', form=form)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))

@app.route('/index')
@login_required
def index():
    user = {'title': 'Autumn', 'username': session.get('username')}
    return render_template('index.html', title='Autumn', user=user)

@app.route('/about')
@login_required
def about():
    return render_template('about.html', title='About')

@app.route('/contact')
@login_required
def contact():
    return render_template('contact.html', title='Contact Us')
from collections import Counter

@app.route('/analytics')
@login_required
def analytics():
    return render_template('analytics.html', title='Analytics')

@app.route('/api/analytics/user_signups')
@login_required
def user_signups_api():
    pipeline = [
        {
            "$group": {
                "_id": {
                    "$dateToString": {"format": "%Y-%m-%d", "date": "$createdAt"}
                },
                "count": {"$sum": 1}
            }
        },
        {"$sort": {"_id": 1}}
    ]
    user_signups = list(db.users.aggregate(pipeline))
    labels = [entry['_id'] for entry in user_signups]
    values = [entry['count'] for entry in user_signups]
    return jsonify({'labels': labels, 'values': values})

@app.route('/api/analytics/door_status')
@login_required
def door_status_api():
    status_counts = Counter(door_statuses.values())
    return jsonify({'labels': list(status_counts.keys()), 'values': list(status_counts.values())})

@app.route('/dashboard/<floor>')
@login_required
def dashboard(floor):
    if floor not in floor_map_files:
        flash('Invalid floor selected.')
        return redirect(url_for('dashboard', floor='1'))
    return render_template(
        'dashboard.html',
        floor=floor,
        svg_file=floor_map_files[floor]['file'],
        floor_title=floor_map_files[floor]['title'],
        doors_monitored=len(doors_per_floor.get(floor, [])),
        recent_alerts=[] if floor != '2' else []
    )

@app.route('/api/doors/<floor>')
@login_required
def doors_api(floor):
    # Get doors from in-memory dictionary
    doors = doors_per_floor.get(floor, [])
    
    # Create response data
    data = {door_id: door_statuses.get(door_id, 'unknown') for door_id in doors}
    
    # Add door coordinates from database
    door_details = {}
    for door_id in doors:
        door_doc = db.doors_collection.find_one({"door_id": door_id, "floor": floor})
        if door_doc:
            door_details[door_id] = {
                "status": door_statuses.get(door_id, 'unknown'),
                "type": door_doc.get('door_type'),
                "x": door_doc.get('x'),
                "y": door_doc.get('y')
            }
    
    return jsonify({"statuses": data, "details": door_details})

# Admin Panel Routes
@app.route('/admin')
@admin_required
def admin_panel():
    # Get all users
    users = list(db.users.find({}, {"password": 0}))  # Exclude password field
    
    # Get audit logs (mock data for now)
    audit_logs = [
        {
            'timestamp': '2024-01-15 10:30:00',
            'user': 'admin',
            'action': 'User Login',
            'action_type': 'login',
            'target': None,
            'result': 'success'
        },
        {
            'timestamp': '2024-01-15 10:35:00',
            'user': 'admin',
            'action': 'Door Unlock',
            'action_type': 'door_control',
            'target': 'MainEntrance',
            'result': 'success'
        }
    ]
    
    return render_template('admin.html', 
                         users=users,
                         audit_logs=audit_logs,
                         total_users=len(users),
                         active_sessions=1,  # Mock data
                         pending_actions=0,  # Mock data
                         security_alerts=0)  # Mock data

@app.route('/profile')
@login_required
def profile():
    user = db.users.find_one({"username": session.get('username')}, {"password": 0})
    
    # Mock recent activities
    recent_activities = [
        {
            'timestamp': '2024-01-15 10:30:00',
            'action': 'Login',
            'type': 'login',
            'details': 'Successful login from web interface'
        }
    ]
    
    return render_template('profile.html', user=user, recent_activities=recent_activities)

# API Routes for Admin Functions
@app.route('/api/add-user', methods=['POST'])
@admin_required
def add_user_api():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        role = data.get('role', 'viewer')
        
        if db.users.find_one({"username": username}):
            return jsonify({'success': False, 'error': 'Username already exists'})
        
        hashed_password = ph.hash(password)
        user = {
            "username": username,
            "password": hashed_password,
            "role": role,
            "active": True,
            "createdAt": datetime.utcnow(),
            "last_login": None
        }
        
        db.users.insert_one(user)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/edit-user', methods=['PUT'])
@admin_required
def edit_user_api():
    try:
        data = request.get_json()
        username = data.get('username')
        role = data.get('role')
        password = data.get('password')
        
        update_data = {"role": role}
        if password:
            update_data["password"] = ph.hash(password)
        
        db.users.update_one({"username": username}, {"$set": update_data})
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/toggle-user-status', methods=['POST'])
@admin_required
def toggle_user_status_api():
    try:
        data = request.get_json()
        username = data.get('username')
        
        user = db.users.find_one({"username": username})
        if not user:
            return jsonify({'success': False, 'error': 'User not found'})
        
        new_status = not user.get('active', True)
        db.users.update_one({"username": username}, {"$set": {"active": new_status}})
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/delete-user', methods=['DELETE'])
@admin_required
def delete_user_api():
    try:
        data = request.get_json()
        username = data.get('username')
        
        if username == session.get('username'):
            return jsonify({'success': False, 'error': 'Cannot delete your own account'})
        
        db.users.delete_one({"username": username})
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/door-control', methods=['POST'])
@admin_required
def door_control_api():
    try:
        data = request.get_json()
        door_id = data.get('door_id')
        action = data.get('action')
        floor = data.get('floor')
        
        # Mock door control - replace with actual hardware integration
        if action in ['lock', 'unlock']:
            # Simulate door control
            new_status = 'locked' if action == 'lock' else 'open'
            door_statuses[door_id] = new_status
            
            # Log the action (in a real system, this would go to audit log)
            print(f"Door {door_id} on floor {floor} {action}ed by {session.get('username')}")
            
            return jsonify({'success': True, 'new_status': new_status})
        else:
            return jsonify({'success': False, 'error': 'Invalid action'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/emergency-lockdown', methods=['POST'])
@admin_required
def emergency_lockdown_api():
    try:
        # Mock emergency lockdown - lock all doors
        for door_id in door_statuses:
            door_statuses[door_id] = 'locked'
        
        print(f"EMERGENCY LOCKDOWN activated by {session.get('username')}")
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/emergency-unlock', methods=['POST'])
@admin_required
def emergency_unlock_api():
    try:
        # Mock emergency unlock - unlock all doors
        for door_id in door_statuses:
            door_statuses[door_id] = 'open'
        
        print(f"EMERGENCY UNLOCK activated by {session.get('username')}")
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/change-password', methods=['POST'])
@login_required
def change_password_api():
    try:
        data = request.get_json()
        current_password = data.get('current_password')
        new_password = data.get('new_password')
        
        user = db.users.find_one({"username": session.get('username')})
        if not user:
            return jsonify({'success': False, 'error': 'User not found'})
        
        try:
            ph.verify(user['password'], current_password)
        except VerifyMismatchError:
            return jsonify({'success': False, 'error': 'Current password is incorrect'})
        
        hashed_password = ph.hash(new_password)
        db.users.update_one(
            {"username": session.get('username')},
            {"$set": {"password": hashed_password}}
        )
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/add-door', methods=['POST'])
@admin_required
def add_door_api():
    try:
        data = request.get_json()
        door_id = data.get('door_id')
        door_type = data.get('door_type')
        door_status = data.get('door_status')
        floor = data.get('floor')
        x = data.get('x')
        y = data.get('y')
        
        # Validate required fields
        if not all([door_id, door_type, door_status, floor, x is not None, y is not None]):
            return jsonify({'success': False, 'error': 'Missing required fields'})
        
        # Check if door ID already exists in the database
        existing_door = db.doors_collection.find_one({"door_id": door_id})
        if existing_door:
            return jsonify({'success': False, 'error': 'Door ID already exists'})
        
        # Create door document
        door_document = {
            "door_id": door_id,
            "door_type": door_type,
            "door_status": door_status,
            "floor": floor,
            "x": x,
            "y": y,
            "created_by": session.get('username'),
            "created_at": datetime.now()
        }
        
        # Insert door into database
        db.doors_collection.insert_one(door_document)
        
        # Also update in-memory dictionaries for current session
        if floor not in doors_per_floor:
            doors_per_floor[floor] = []
        doors_per_floor[floor].append(door_id)
        door_statuses[door_id] = door_status
        
        # Log the action
        print(f"Door {door_id} added to floor {floor} by {session.get('username')} at coordinates ({x}, {y})")
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/delete-door', methods=['DELETE'])
@admin_required
def delete_door_api():
    try:
        data = request.get_json()
        door_id = data.get('door_id')
        floor = data.get('floor')
        
        # Validate required fields
        if not door_id or not floor:
            return jsonify({'success': False, 'error': 'Missing door ID or floor'})
        
        # Delete door from database
        result = db.doors_collection.delete_one({"door_id": door_id, "floor": floor})
        
        if result.deleted_count == 0:
            return jsonify({'success': False, 'error': 'Door not found in database'})
        
        # Also update in-memory dictionaries for current session
        if floor in doors_per_floor and door_id in doors_per_floor[floor]:
            doors_per_floor[floor].remove(door_id)
        
        if door_id in door_statuses:
            del door_statuses[door_id]
        
        # Log the action
        print(f"Door {door_id} deleted from floor {floor} by {session.get('username')}")
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})
