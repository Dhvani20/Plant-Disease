from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.models.user_model import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        name = request.form.get('name', email.split('@')[0])
        location = request.form.get('location', 'India')

        if User.find_by_email(email):
            flash('Email already registered.', 'danger')
            return redirect(url_for('auth.login'))

        User.create_user(email, password, name, location)
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.find_by_email(email)
        if user and User.check_password(email, password):
            session['user_id'] = str(user['_id'])
            session['username'] = user.get('name', email.split('@')[0])
            session['email'] = email
            flash('Login successful!', 'success')
            return redirect(url_for('main.dashboard'))
        else:
            flash('Invalid email or password.', 'danger')

    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))
@auth_bp.route('/update-profile', methods=['POST'])
def update_profile():
    from app import mongo
    from bson import ObjectId
    
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    name = request.form.get('name')
    location = request.form.get('location')
    
    mongo.db.users.update_one(
        {"_id": ObjectId(session["user_id"])},
        {"$set": {
            "name": name,
            "location": location
        }}
    )
    
    session["username"] = name
    flash("Profile updated successfully!", "success")
    return redirect(url_for('main.profile'))
