# Upgrade Plant Disease Web Application

The user requested an upgrade to an existing Flask + MongoDB project. However, the current workspace `c:\Users\dhvan\plant_disease_app` only contains a `venv` directory and no existing files.

Therefore, I will create a complete, modular Flask application from scratch that adheres to the user's constraints and incorporates all the requested features.

## Proposed Changes

We will establish a modular Blueprint architecture for the app. 

### Core Application
#### [NEW] [requirements.txt](file:///c:/Users/dhvan/plant_disease_app/requirements.txt)
Dependencies: `flask`, `pymongo`, `python-dotenv`, `pillow`, `opencv-python`, `flask-bcrypt`.
#### [NEW] [.env](file:///c:/Users/dhvan/plant_disease_app/.env)
MongoDB and Flask secrets.
#### [NEW] [app.py](file:///c:/Users/dhvan/plant_disease_app/app.py)
Flask app factory and blueprint registration.
#### [NEW] [database.py](file:///c:/Users/dhvan/plant_disease_app/database.py)
PyMongo connection setup.

### Routes
#### [NEW] [routes/auth.py](file:///c:/Users/dhvan/plant_disease_app/routes/auth.py)
Register, login, logout, session management.
#### [NEW] [routes/dashboard.py](file:///c:/Users/dhvan/plant_disease_app/routes/dashboard.py)
User history and reports display.
#### [NEW] [routes/disease.py](file:///c:/Users/dhvan/plant_disease_app/routes/disease.py)
Image upload, validation, mock disease detection, severity assessment, treatment recommendation.
#### [NEW] [routes/feedback.py](file:///c:/Users/dhvan/plant_disease_app/routes/feedback.py)
Feedback and post-treatment image submission.

### Services (Logic)
#### [NEW] [services/image_processing.py](file:///c:/Users/dhvan/plant_disease_app/services/image_processing.py)
OpenCV image validation (blur, brightness).
#### [NEW] [services/disease_detection.py](file:///c:/Users/dhvan/plant_disease_app/services/disease_detection.py)
Mock disease prediction and severity assessment.
#### [NEW] [services/treatment_service.py](file:///c:/Users/dhvan/plant_disease_app/services/treatment_service.py)
Treatment recommendation lookup.

### Frontend (Templates & Static)
#### [NEW] [templates/base.html](file:///c:/Users/dhvan/plant_disease_app/templates/base.html)
Bootstrap 5 layout, navbar, flash messages snippet.
#### [NEW] [templates/login.html](file:///c:/Users/dhvan/plant_disease_app/templates/login.html)
#### [NEW] [templates/register.html](file:///c:/Users/dhvan/plant_disease_app/templates/register.html)
#### [NEW] [templates/dashboard.html](file:///c:/Users/dhvan/plant_disease_app/templates/dashboard.html)
History table/cards.
#### [NEW] [templates/upload.html](file:///c:/Users/dhvan/plant_disease_app/templates/upload.html)
#### [NEW] [templates/result.html](file:///c:/Users/dhvan/plant_disease_app/templates/result.html)
Disease detection outcome and treatments.
#### [NEW] [static/css/style.css](file:///c:/Users/dhvan/plant_disease_app/static/css/style.css)
Custom styling.

## Open Questions

> [!WARNING]
> I noticed that the current workspace directory `c:\Users\dhvan\plant_disease_app` only contains a `venv` folder and no existing code. If you meant to apply this to an existing codebase located elsewhere, please let me know. 
> Otherwise, if this is a fresh workspace and you'd like me to build it out as specified above, approve this plan and I'll generate the entire application!

## Verification Plan

### Automated Tests
1. Verify `flask run` successfully starts the server
2. Check MongoDB connections.

### Manual Verification
1. User can register/login.
2. User can upload a dummy leaf image.
3. System outputs mock disease, severity, and treatments.
4. User history appears on the dashboard.
