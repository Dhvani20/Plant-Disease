from flask import Blueprint, render_template, session, redirect, url_for, flash
from app.models.report_model import Report
from app.models.user_model import User

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def is_admin():
    # Simplistic admin check. For real-world, we'd have a role field in DB.
    # In this logic, 'admin' in email denotes admin for demonstration.
    return 'user' in session and 'admin' in session['user'].lower()

@admin_bp.route('/')
def dashboard():
    if not is_admin():
        flash('Access Denied: Admins Only.', 'danger')
        return redirect(url_for('main.dashboard'))
        
    users = User.get_all_users()
    reports = Report.get_all_reports()
    
    return render_template('admin.html', users=users, reports=reports)
