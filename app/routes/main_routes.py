from flask import Blueprint, render_template, session, redirect, url_for, request, jsonify, flash
from app.models.report_model import Report
from app.services.weather_service import get_weather
from app.utils.decorators import login_required
from bson import ObjectId
from app import mongo
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    user_id = session["user_id"]
    
    status_filter = request.args.get('status')
    filters = {}
    if status_filter: filters['status'] = status_filter

    history = Report.get_user_reports(user_id, filters)
    stats = Report.get_stats(user_id)
    distribution = Report.get_disease_distribution(user_id)
    
    # Mock location for weather based on user if available
    user = mongo.db.users.find_one({"_id": ObjectId(user_id)})
    location = user.get('location', 'Bangalore, India')
    weather = get_weather(location)
    
    return render_template('dashboard.html', 
                           history=history,
                           total_reports=stats['total'],
                           healthy_count=stats['healthy'],
                           diseased_count=stats['diseased'],
                           weather=weather,
                           chart_labels=distribution['labels'],
                           chart_values=distribution['values'],
                           active_status=status_filter)

@main_bp.route('/profile')
@login_required
def profile():
    user_id = session["user_id"]
    user = mongo.db.users.find_one({"_id": ObjectId(user_id)})
    stats = Report.get_stats(user_id)
    return render_template('profile.html', user=user, stats=stats)

@main_bp.route('/report/<id>')
@login_required
def report(id):
    result = mongo.db.history.find_one({"_id": ObjectId(id)})
    return render_template("report.html", result=result)
