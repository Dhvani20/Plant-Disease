from flask import Blueprint, render_template, request, flash, redirect, url_for, session, current_app
from werkzeug.utils import secure_filename
import os
import uuid
from app.models.report_model import Report
from app.services.ml_service import predict_disease, is_leaf_image
from app.utils.decorators import login_required

prediction_bp = Blueprint('prediction', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@prediction_bp.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        if 'images' not in request.files:
            flash('No images part', 'danger')
            return redirect(request.url)
            
        files = request.files.getlist('images')
        
        if not files or files[0].filename == '':
            flash('No images selected', 'danger')
            return redirect(request.url)
            
        last_id = None
        count = 0
        
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                unique_filename = f"{uuid.uuid4().hex}_{filename}"
                filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                
                # Step 1: Validate if it's a leaf image
                if not is_leaf_image(filepath):
                    os.remove(filepath) # Remove invalid image
                    flash(f"'{file.filename}' is not a valid plant image. Only plant/leaf images are allowed.", "danger")
                    continue

                # Step 2: Predict using ML Service
                prediction = predict_disease(filepath)
                
                if "error" in prediction:
                    flash(f"Error processing {file.filename}: {prediction['error']}", "warning")
                    continue
                
                # Save to Database
                report_data = {
                    "user_id": session['user_id'],
                    "plant_name": prediction['identified_name'],
                    "image_name": unique_filename,
                    "plant": prediction['plant'],
                    "disease": prediction['disease'],
                    "severity": prediction['severity'],
                    "treatment": prediction['treatment'],
                    "prevention": prediction['prevention'],
                    "best_practices": prediction['best_practices'],
                    "confidence": prediction['confidence']
                }
                last_id = Report.create_report(report_data)
                count += 1
                
        if count == 0:
            flash('No valid images were processed.', 'danger')
            return redirect(request.url)

        if count == 1:
            flash('Analysis complete!', 'success')
            return redirect(url_for('main.report', id=str(last_id)))
        else:
            flash(f'Batch analysis of {count} images complete!', 'success')
            return redirect(url_for('main.dashboard'))

    return render_template('upload.html')

@prediction_bp.route('/delete-report/<report_id>', methods=['POST'])
@login_required
def delete_report(report_id):
    Report.delete_report(report_id)
    flash('Report deleted successfully.', 'success')
    return redirect(url_for('main.dashboard'))
