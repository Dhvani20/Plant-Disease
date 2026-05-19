from flask import Blueprint, render_template, request, flash, redirect, url_for, session, current_app
from werkzeug.utils import secure_filename
import os
from app.models.feedback_model import Feedback
from app.models.report_model import Report

feedback_bp = Blueprint('feedback', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@feedback_bp.route('/feedback/<report_id>', methods=['GET', 'POST'])
def submit_feedback(report_id):
    if 'user' not in session:
        return redirect(url_for('auth.login'))
        
    report = Report.get_report_by_id(report_id)
    if not report or report['user'] != session['user']:
        flash('Invalid report.', 'danger')
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        status = request.form.get('status')
        if 'file' not in request.files:
            flash('Please upload a post-treatment image.', 'danger')
            return redirect(request.url)
            
        file = request.files['file']
        if file.filename == '':
            flash('No image selected', 'danger')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename('feedback_' + file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            relative_path = f"uploads/{filename}"
            Feedback.create_feedback(report_id, relative_path, status)
            
            flash('Feedback submitted successfully! Thank you.', 'success')
            return redirect(url_for('main.dashboard'))
            
    return render_template('feedback.html', report=report)
