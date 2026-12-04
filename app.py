"""
KRISHI MITRA 360° - Main Application Entrypoint & Backend Routing
Team: BhoomiByte | Hackathon: INVENTRON 2026
"""

import os
import json
from datetime import datetime, date, timedelta
from flask import (
    Flask, render_template, request, redirect, url_for, flash,
    session, jsonify, g
)
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

load_dotenv()

from config import Config
from models import (
    db, User, FarmerProfile, Farm, CropRecommendation, DiseaseScan,
    WeatherRecord, SoilRecord, MarketPrice, FarmingTask, Livestock,
    Expense, CommunityPost, CommunityReply, Notification, GovernmentScheme
)
from database import init_db
from ai_models.crop_advisor import recommend_crops
from ai_models.disease_scanner import analyze_crop_image
from ai_models.chatbot_nlp import process_farmer_query
from services.weather_service import get_weather_data, KARNATAKA_DISTRICTS
from services.market_service import get_all_market_prices, get_commodity_comparison

app = Flask(__name__)
app.config.from_object(Config)

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Initialize database
db.init_app(app)
init_db(app)

# Helper: Authentication decorator
def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('ದಯವಿಟ್ಟು ಲಾಗಿನ್ ಮಾಡಿ / Please login to access this page.', 'warning')
            return redirect(url_for('login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('role') != 'admin':
            flash('Access restricted to BhoomiByte Administrators.', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Context processor for global templates variables
@app.context_processor
def inject_global_data():
    current_user = None
    unread_notifications = []
    preferred_lang = session.get('lang', 'kn')

    if 'user_id' in session:
        current_user = db.session.get(User, session['user_id'])
        if current_user:
            unread_notifications = Notification.query.filter_by(
                user_id=current_user.id, is_read=False
            ).order_by(Notification.created_at.desc()).limit(5).all()

    return {
        'current_user': current_user,
        'unread_notifications': unread_notifications,
        'preferred_lang': preferred_lang,
        'now': datetime.now(),
        'karnataka_districts': list(KARNATAKA_DISTRICTS.keys())
    }

# Language switcher
@app.route('/set-language/<lang>')
def set_language(lang):
    if lang in ['kn', 'en', 'hi']:
        session['lang'] = lang
        if 'user_id' in session:
            u = User.query.get(session['user_id'])
            if u:
                u.preferred_language = lang
                db.session.commit()
    return redirect(request.referrer or url_for('index'))


# -----------------------------------------------------------------------------
# 1. LANDING PAGE
# -----------------------------------------------------------------------------
@app.route('/')
def index():
    weather_sample = get_weather_data("Mandya")
    market_sample = get_all_market_prices()
    top_schemes = GovernmentScheme.query.limit(3).all()
    return render_template(
        'index.html',
        weather=weather_sample,
        market=market_sample,
        top_schemes=top_schemes
    )


# -----------------------------------------------------------------------------
# 2. AUTHENTICATION (Register, Login, Logout, Forgot Password)
# -----------------------------------------------------------------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        full_name = request.form.get('full_name', '').strip()
        phone = request.form.get('phone', '').strip()
        username = request.form.get('username', '').strip().lower()
        password = request.form.get('password', '')
        district = request.form.get('district', 'Mandya')
        taluk = request.form.get('taluk', '')
        village = request.form.get('village', '')
        land_size = float(request.form.get('land_size', 2.0))
        primary_crops = request.form.get('primary_crops', 'Ragi, Paddy')
        preferred_lang = request.form.get('preferred_language', 'kn')

        if not full_name or not phone or not username or not password:
            flash('All mandatory fields must be filled.', 'danger')
            return redirect(url_for('register'))

        if User.query.filter((User.phone == phone) | (User.username == username)).first():
            flash('Phone number or username already registered. Please login.', 'warning')
            return redirect(url_for('login'))

        new_user = User(
            full_name=full_name,
            phone=phone,
            username=username,
            role='farmer',
            preferred_language=preferred_lang
        )
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        # Create Profile & Default Farm
        profile = FarmerProfile(
            user_id=new_user.id,
            district=district,
            taluk=taluk,
            village=village,
            landholding_acres=land_size,
            primary_crops=primary_crops
        )
        farm = Farm(
            user_id=new_user.id,
            farm_name=f"{full_name}'s Farm",
            land_size_acres=land_size,
            soil_type="Red Loamy"
        )
        # Create Welcome notification
        note = Notification(
            user_id=new_user.id,
            title="ಸ್ವಾಗತ / Welcome to Krishi Mitra 360°!",
            message="Your smart digital farming journey begins. Explore crop advice, disease scanner and market rates.",
            category="general",
            link_url="/dashboard"
        )
        db.session.add_all([profile, farm, note])
        db.session.commit()

        flash('ಖಾತೆ ಯಶಸ್ವಿಯಾಗಿ ರಚನೆಯಾಗಿದೆ! Registration successful! Please login.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        identifier = request.form.get('identifier', '').strip()  # phone or username
        password = request.form.get('password', '')

        user = User.query.filter(
            (User.username == identifier.lower()) | (User.phone == identifier)
        ).first()

        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['full_name'] = user.full_name
            session['role'] = user.role
            session['lang'] = user.preferred_language or 'kn'

            flash(f"ನಮಸ್ಕಾರ, {user.full_name}! ಲಾಗಿನ್ ಯಶಸ್ವಿಯಾಗಿದೆ.", 'success')
            next_url = request.args.get('next')
            if user.role == 'admin':
                return redirect(next_url or url_for('admin_dashboard'))
            return redirect(next_url or url_for('dashboard'))
        else:
            flash('ಅಮಾನ್ಯ ವಿವರಗಳು! Invalid phone/username or password.', 'danger')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('ಯಶಸ್ವಿಯಾಗಿ ನಿರ್ಗಮಿಸಲಾಗಿದೆ. Successfully logged out.', 'info')
    return redirect(url_for('index'))


@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        phone = request.form.get('phone', '').strip()
        new_password = request.form.get('new_password', '')
        user = User.query.filter_by(phone=phone).first()
        if user:
            user.set_password(new_password)
            db.session.commit()
            flash('ಪಾಸ್‌ವರ್ಡ್ ಯಶಸ್ವಿಯಾಗಿ ಬದಲಾಗಿದೆ! Password updated successfully. Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash('ಈ ಮೊಬೈಲ್ ಸಂಖ್ಯೆ ನೋಂದಣಿಯಾಗಿಲ್ಲ. Phone number not found.', 'danger')
    return render_template('forgot_password.html')


# -----------------------------------------------------------------------------
# 3. FARMER DASHBOARD
# -----------------------------------------------------------------------------
@app.route('/dashboard')
@login_required
def dashboard():
    user = db.session.get(User, session['user_id'])
    profile = user.profile or FarmerProfile.query.filter_by(user_id=user.id).first()
    district = profile.district if profile else "Mandya"

    weather = get_weather_data(district)
    tasks = FarmingTask.query.filter_by(user_id=user.id).order_by(FarmingTask.due_date.asc()).limit(4).all()
    recent_scans = DiseaseScan.query.filter_by(user_id=user.id).order_by(DiseaseScan.created_at.desc()).limit(3).all()
    recommendation = CropRecommendation.query.filter_by(user_id=user.id).order_by(CropRecommendation.created_at.desc()).first()
    rec_crops = json.loads(recommendation.recommendations_json) if recommendation else []
    
    market_summary = get_all_market_prices(district_filter=district)
    if not market_summary['items']:
        market_summary = get_all_market_prices()  # fallback to all mandis

    # Expense summary
    expenses = Expense.query.filter_by(user_id=user.id).all()
    total_income = sum(e.amount for e in expenses if e.transaction_type == 'Income')
    total_expense = sum(e.amount for e in expenses if e.transaction_type == 'Expense')
    net_profit = total_income - total_expense

    livestock_count = Livestock.query.filter_by(user_id=user.id).count()

    return render_template(
        'dashboard.html',
        user=user,
        profile=profile,
        weather=weather,
        tasks=tasks,
        recent_scans=recent_scans,
        rec_crops=rec_crops[:2],
        market_items=market_summary['items'][:4],
        total_income=total_income,
        total_expense=total_expense,
        net_profit=net_profit,
        livestock_count=livestock_count
    )


# -----------------------------------------------------------------------------
# 4. AI CROP ADVISOR
# -----------------------------------------------------------------------------
@app.route('/crop-advisor', methods=['GET', 'POST'])
@login_required
def crop_advisor():
    user = db.session.get(User, session['user_id'])
    profile = user.profile
    default_district = profile.district if profile else "Mandya"
    default_land = profile.landholding_acres if profile else 3.0

    recommendations = None
    input_data = {
        'location': default_district,
        'soil_type': 'Red Loamy',
        'soil_ph': 6.5,
        'n_val': 65,
        'p_val': 35,
        'k_val': 40,
        'land_size': default_land,
        'season': 'Kharif',
        'water_availability': 'Moderate'
    }

    if request.method == 'POST':
        input_data['location'] = request.form.get('location', default_district)
        input_data['soil_type'] = request.form.get('soil_type', 'Red Loamy')
        input_data['soil_ph'] = float(request.form.get('soil_ph', 6.5))
        input_data['n_val'] = request.form.get('n_val')
        input_data['p_val'] = request.form.get('p_val')
        input_data['k_val'] = request.form.get('k_val')
        input_data['land_size'] = float(request.form.get('land_size', default_land))
        input_data['season'] = request.form.get('season', 'Kharif')
        input_data['water_availability'] = request.form.get('water_availability', 'Moderate')

        recommendations = recommend_crops(
            location=input_data['location'],
            soil_type=input_data['soil_type'],
            soil_ph=input_data['soil_ph'],
            n_val=input_data['n_val'],
            p_val=input_data['p_val'],
            k_val=input_data['k_val'],
            land_size=input_data['land_size'],
            season=input_data['season'],
            water_source=input_data['water_availability']
        )

        # Save to database
        crop_rec = CropRecommendation(
            user_id=user.id,
            location=input_data['location'],
            soil_type=input_data['soil_type'],
            soil_ph=input_data['soil_ph'],
            n_value=float(input_data['n_val']) if input_data['n_val'] else None,
            p_value=float(input_data['p_val']) if input_data['p_val'] else None,
            k_value=float(input_data['k_val']) if input_data['k_val'] else None,
            land_size=input_data['land_size'],
            season=input_data['season'],
            water_availability=input_data['water_availability'],
            recommendations_json=json.dumps(recommendations)
        )
        db.session.add(crop_rec)
        db.session.commit()
        flash('AI ಬೆಳೆ ಶಿಫಾರಸು ಯಶಸ್ವಿಯಾಗಿ ಸಿದ್ಧವಾಗಿದೆ! Crop recommendations generated.', 'success')

    # Load history
    history = CropRecommendation.query.filter_by(user_id=user.id).order_by(CropRecommendation.created_at.desc()).limit(5).all()

    return render_template(
        'crop_advisor.html',
        input_data=input_data,
        recommendations=recommendations,
        history=history
    )


# -----------------------------------------------------------------------------
# 5. AI DISEASE SCANNER
# -----------------------------------------------------------------------------
@app.route('/disease-scanner', methods=['GET', 'POST'])
@login_required
def disease_scanner():
    user = db.session.get(User, session['user_id'])
    scan_result = None

    if request.method == 'POST':
        crop_name = request.form.get('crop_name', 'Tomato')
        file = request.files.get('leaf_image')

        if not file or file.filename == '':
            flash('ದಯವಿಟ್ಟು ಎಲೆಯ ಫೋಟೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ / Please upload a leaf photo.', 'warning')
            return redirect(url_for('disease_scanner'))

        if file and allowed_file(file.filename):
            filename = f"scan_{user.id}_{int(datetime.now().timestamp())}_{secure_filename(file.filename)}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)

            # Computer vision image analysis
            scan_result = analyze_crop_image(file_path, crop_hint=crop_name)

            if scan_result.get('success'):
                # Save scan record
                new_scan = DiseaseScan(
                    user_id=user.id,
                    crop_name=crop_name,
                    image_path=filename,
                    detected_disease=scan_result['detected_disease'],
                    confidence_score=scan_result['confidence_score'],
                    severity=scan_result['severity'],
                    symptoms=scan_result['symptoms'],
                    chemical_treatment=scan_result['chemical_treatment'],
                    organic_treatment=scan_result['organic_treatment'],
                    prevention_tips=scan_result['prevention_tips'],
                    expert_consulted=False
                )
                db.session.add(new_scan)
                db.session.commit()
                scan_result['db_id'] = new_scan.id
                flash('ರೋಗ ಪರೀಕ್ಷೆ ಪೂರ್ಣಗೊಂಡಿದೆ! Crop health screening completed.', 'success')
            else:
                flash(f"Scanning failed: {scan_result.get('error')}", 'danger')

    scans = DiseaseScan.query.filter_by(user_id=user.id).order_by(DiseaseScan.created_at.desc()).all()
    return render_template('disease_scanner.html', scan_result=scan_result, scans=scans)


@app.route('/api/consult-expert/<int:scan_id>', methods=['POST'])
@login_required
def consult_expert(scan_id):
    scan = DiseaseScan.query.get_or_404(scan_id)
    scan.expert_consulted = True
    
    # Notify expert users
    note = Notification(
        user_id=session['user_id'],
        title="Expert Consultation Requested",
        message=f"Your request for '{scan.detected_disease}' has been forwarded to UAS Bangalore KVK scientists.",
        category="disease",
        link_url="/disease-scanner"
    )
    db.session.add(note)
    db.session.commit()
    return jsonify({"success": True, "message": "Consultation request dispatched to KVK Agricultural Extension Scientists."})


# -----------------------------------------------------------------------------
# 6. WEATHER ASSISTANT
# -----------------------------------------------------------------------------
@app.route('/weather')
@login_required
def weather():
    user = db.session.get(User, session['user_id'])
    profile = user.profile
    default_district = profile.district if profile else "Mandya"
    selected_district = request.args.get('district', default_district)

    weather_data = get_weather_data(selected_district)
    return render_template('weather.html', weather=weather_data, selected_district=selected_district)


# -----------------------------------------------------------------------------
# 7. SOIL AND FERTILIZER GUIDE
# -----------------------------------------------------------------------------
@app.route('/soil-guide', methods=['GET', 'POST'])
@login_required
def soil_guide():
    user = db.session.get(User, session['user_id'])
    soil_record = SoilRecord.query.filter_by(user_id=user.id).order_by(SoilRecord.test_date.desc()).first()

    calc_result = None
    if request.method == 'POST':
        crop = request.form.get('target_crop', 'Ragi')
        area = float(request.form.get('area_acres', 1.0))
        organic_pref = request.form.get('organic_preference', 'integrated')

        # NPK Fertilizer calculation per acre
        # Standards: Ragi N:P:K = 50:40:25 kg/acre; Paddy = 60:30:30; Sugarcane = 100:50:50
        dosages = {
            "Ragi": {"n": 40, "p": 25, "k": 20, "urea": 65, "dap": 55, "mop": 35, "fym_tonnes": 4.0},
            "Paddy": {"n": 50, "p": 25, "k": 25, "urea": 85, "dap": 55, "mop": 42, "fym_tonnes": 5.0},
            "Sugarcane": {"n": 100, "p": 50, "k": 50, "urea": 160, "dap": 110, "mop": 85, "fym_tonnes": 10.0},
            "Tomato": {"n": 60, "p": 45, "k": 50, "urea": 95, "dap": 98, "mop": 85, "fym_tonnes": 8.0},
            "Maize": {"n": 60, "p": 30, "k": 25, "urea": 100, "dap": 65, "mop": 42, "fym_tonnes": 4.0}
        }
        ref = dosages.get(crop, dosages["Ragi"])

        calc_result = {
            "crop": crop,
            "area": area,
            "organic_preference": organic_pref,
            "urea_kg": round(ref["urea"] * area, 1),
            "dap_kg": round(ref["dap"] * area, 1),
            "mop_kg": round(ref["mop"] * area, 1),
            "fym_tonnes": round(ref["fym_tonnes"] * area, 1),
            "vermicompost_kg": round(500 * area, 1),
            "jeevamrutha_litres": round(200 * area, 1),
            "neem_cake_kg": round(150 * area, 1)
        }

    return render_template('soil_guide.html', soil_record=soil_record, calc_result=calc_result)


# -----------------------------------------------------------------------------
# 8. MARKET CONNECT
# -----------------------------------------------------------------------------
@app.route('/market-connect')
@login_required
def market_connect():
    search = request.args.get('search', '')
    commodity = request.args.get('commodity', 'All')
    district = request.args.get('district', 'All')

    market_data = get_all_market_prices(search_query=search, commodity_filter=commodity, district_filter=district)
    comparison = get_commodity_comparison(commodity if commodity != 'All' else 'Ragi')

    return render_template(
        'market_prices.html',
        market_data=market_data,
        search=search,
        selected_commodity=commodity,
        selected_district=district,
        comparison=comparison
    )


# -----------------------------------------------------------------------------
# 9. MULTILINGUAL VOICE ASSISTANT
# -----------------------------------------------------------------------------
@app.route('/voice-assistant')
@login_required
def voice_assistant():
    return render_template('voice_assistant.html')


@app.route('/api/voice-query', methods=['POST'])
@login_required
def api_voice_query():
    data = request.get_json() or {}
    query_text = data.get('query', '')
    lang = data.get('language', session.get('lang', 'kn'))

    result = process_farmer_query(query_text, language=lang)
    return jsonify(result)


# -----------------------------------------------------------------------------
# 10. SMART IRRIGATION
# -----------------------------------------------------------------------------
@app.route('/irrigation', methods=['GET', 'POST'])
@login_required
def irrigation():
    user = db.session.get(User, session['user_id'])
    profile = user.profile
    calc = None

    if request.method == 'POST':
        crop = request.form.get('crop', 'Ragi')
        growth_stage = request.form.get('growth_stage', 'Vegetative')
        soil_type = request.form.get('soil_type', 'Red Loamy')
        area_acres = float(request.form.get('area_acres', 1.0))
        irrigation_type = request.form.get('irrigation_type', 'Drip')

        # Water requirement estimation
        crop_kc = {
            "Ragi": {"Initial": 0.4, "Vegetative": 0.85, "Flowering": 1.1, "Maturity": 0.65},
            "Paddy": {"Initial": 1.1, "Vegetative": 1.25, "Flowering": 1.35, "Maturity": 0.95},
            "Sugarcane": {"Initial": 0.5, "Vegetative": 1.15, "Flowering": 1.25, "Maturity": 0.75},
            "Tomato": {"Initial": 0.45, "Vegetative": 0.9, "Flowering": 1.15, "Maturity": 0.8},
            "Maize": {"Initial": 0.4, "Vegetative": 0.95, "Flowering": 1.2, "Maturity": 0.6}
        }
        kc = crop_kc.get(crop, {}).get(growth_stage, 0.9)
        eto_daily_mm = 4.8  # Karnataka average reference evapotranspiration
        daily_water_litres = eto_daily_mm * kc * 4046.86 * area_acres  # 1 acre = 4046.86 m2

        if irrigation_type == "Drip":
            efficiency = 0.90
            hours_per_day = round((daily_water_litres / efficiency) / (area_acres * 4000), 1)  # approx emitter rate
        elif irrigation_type == "Sprinkler":
            efficiency = 0.75
            hours_per_day = round((daily_water_litres / efficiency) / (area_acres * 5500), 1)
        else:
            efficiency = 0.55
            hours_per_day = round((daily_water_litres / efficiency) / (area_acres * 8000), 1)

        calc = {
            "crop": crop,
            "stage": growth_stage,
            "soil": soil_type,
            "area": area_acres,
            "method": irrigation_type,
            "daily_litres": int(daily_water_litres / efficiency),
            "run_time_hours": max(0.5, hours_per_day),
            "interval_days": 1 if irrigation_type == "Drip" else (4 if soil_type == "Black Clayey" else 3),
            "savings_litres": int(daily_water_litres * 0.45) if irrigation_type == "Drip" else 0
        }

    return render_template('irrigation.html', calc=calc)


# -----------------------------------------------------------------------------
# 11. FARMING CALENDAR
# -----------------------------------------------------------------------------
@app.route('/calendar', methods=['GET', 'POST'])
@login_required
def calendar():
    user = db.session.get(User, session['user_id'])

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        crop = request.form.get('crop', '')
        task_type = request.form.get('task_type', 'General')
        due_date_str = request.form.get('due_date')
        priority = request.form.get('priority', 'Medium')
        notes = request.form.get('notes', '')

        if title and due_date_str:
            due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date()
            task = FarmingTask(
                user_id=user.id,
                title=title,
                crop=crop,
                task_type=task_type,
                due_date=due_date,
                priority=priority,
                notes=notes
            )
            db.session.add(task)
            db.session.commit()
            flash('ಕೃಷಿ ಕಾರ್ಯ ಯಶಸ್ವಿಯಾಗಿ ಸೇರಿಸಲಾಗಿದೆ! Task added to calendar.', 'success')

    tasks = FarmingTask.query.filter_by(user_id=user.id).order_by(FarmingTask.due_date.asc()).all()
    return render_template('calendar.html', tasks=tasks, today=date.today())


@app.route('/task/toggle/<int:task_id>', methods=['POST'])
@login_required
def toggle_task(task_id):
    task = FarmingTask.query.get_or_404(task_id)
    if task.user_id == session['user_id']:
        task.is_completed = not task.is_completed
        db.session.commit()
    return redirect(url_for('calendar'))


@app.route('/task/delete/<int:task_id>', methods=['POST'])
@login_required
def delete_task(task_id):
    task = FarmingTask.query.get_or_404(task_id)
    if task.user_id == session['user_id']:
        db.session.delete(task)
        db.session.commit()
        flash('ಕಾರ್ಯ ತೆಗೆದುಹಾಕಲಾಗಿದೆ. Task deleted.', 'info')
    return redirect(url_for('calendar'))


# -----------------------------------------------------------------------------
# 12. LIVESTOCK MANAGEMENT
# -----------------------------------------------------------------------------
@app.route('/livestock', methods=['GET', 'POST'])
@login_required
def livestock():
    user = db.session.get(User, session['user_id'])

    if request.method == 'POST':
        tag_id = request.form.get('tag_id', '').strip()
        animal_type = request.form.get('animal_type', 'Cattle')
        breed = request.form.get('breed', '').strip()
        age_months = int(request.form.get('age_months', 24))
        daily_milk = float(request.form.get('daily_milk_litres', 0.0))
        health_status = request.form.get('health_status', 'Healthy')
        last_vax = request.form.get('last_vaccination_date')
        notes = request.form.get('notes', '')

        if tag_id and breed:
            animal = Livestock(
                user_id=user.id,
                tag_id=tag_id,
                animal_type=animal_type,
                breed=breed,
                age_months=age_months,
                daily_milk_litres=daily_milk,
                health_status=health_status,
                last_vaccination_date=datetime.strptime(last_vax, '%Y-%m-%d').date() if last_vax else None,
                next_vaccination_date=datetime.strptime(last_vax, '%Y-%m-%d').date() + timedelta(days=180) if last_vax else date.today() + timedelta(days=60),
                notes=notes
            )
            db.session.add(animal)
            db.session.commit()
            flash('ಜಾನುವಾರು ವಿವರ ಯಶಸ್ವಿಯಾಗಿ ಸೇರಿಸಲಾಗಿದೆ! Livestock animal added.', 'success')

    animals = Livestock.query.filter_by(user_id=user.id).all()
    total_daily_milk = sum(a.daily_milk_litres for a in animals)
    return render_template('livestock.html', animals=animals, total_daily_milk=total_daily_milk)


# -----------------------------------------------------------------------------
# 13. FARMER COMMUNITY
# -----------------------------------------------------------------------------
@app.route('/community', methods=['GET', 'POST'])
@login_required
def community():
    user = db.session.get(User, session['user_id'])
    category_filter = request.args.get('category', 'All')

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        category = request.form.get('category', 'Crops & Seeds')
        file = request.files.get('post_image')

        image_filename = None
        if file and allowed_file(file.filename):
            image_filename = f"community_{user.id}_{int(datetime.now().timestamp())}_{secure_filename(file.filename)}"
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], image_filename))

        if title and content:
            post = CommunityPost(
                user_id=user.id,
                title=title,
                content=content,
                category=category,
                image_path=image_filename
            )
            db.session.add(post)
            db.session.commit()
            flash('ನಿಮ್ಮ ಕೃಷಿ ಪ್ರಶ್ನೆ ಯಶಸ್ವಿಯಾಗಿ ಪ್ರಕಟವಾಗಿದೆ! Community question posted.', 'success')

    query = CommunityPost.query
    if category_filter != 'All':
        query = query.filter_by(category=category_filter)
    posts = query.order_by(CommunityPost.created_at.desc()).all()

    return render_template('community.html', posts=posts, selected_category=category_filter)


@app.route('/community/reply/<int:post_id>', methods=['POST'])
@login_required
def community_reply(post_id):
    content = request.form.get('content', '').strip()
    if content:
        reply = CommunityReply(
            post_id=post_id,
            user_id=session['user_id'],
            content=content,
            is_expert_reply=(session.get('role') in ['expert', 'admin'])
        )
        db.session.add(reply)
        db.session.commit()
        flash('ಉತ್ತರ ದಾಖಲಾಗಿದೆ! Reply posted.', 'success')
    return redirect(url_for('community'))


@app.route('/community/like/<int:post_id>', methods=['POST'])
@login_required
def like_post(post_id):
    post = CommunityPost.query.get_or_404(post_id)
    post.likes_count += 1
    db.session.commit()
    return jsonify({"success": True, "likes": post.likes_count})


# -----------------------------------------------------------------------------
# 14. GOVERNMENT SCHEME FINDER
# -----------------------------------------------------------------------------
@app.route('/schemes')
def schemes():
    category = request.args.get('category', 'All')
    query = GovernmentScheme.query
    if category != 'All':
        query = query.filter_by(category=category)
    all_schemes = query.all()
    return render_template('schemes.html', schemes=all_schemes, selected_category=category)


# -----------------------------------------------------------------------------
# 15. FARM EXPENSE TRACKER
# -----------------------------------------------------------------------------
@app.route('/expense-tracker', methods=['GET', 'POST'])
@login_required
def expense_tracker():
    user = db.session.get(User, session['user_id'])

    if request.method == 'POST':
        ttype = request.form.get('transaction_type', 'Expense')
        category = request.form.get('category', 'Seeds')
        amount = float(request.form.get('amount', 0.0))
        date_str = request.form.get('date')
        crop_act = request.form.get('crop_or_activity', 'General Farm')
        notes = request.form.get('notes', '')

        if amount > 0 and date_str:
            tdate = datetime.strptime(date_str, '%Y-%m-%d').date()
            exp = Expense(
                user_id=user.id,
                transaction_type=ttype,
                category=category,
                amount=amount,
                date=tdate,
                crop_or_activity=crop_act,
                notes=notes
            )
            db.session.add(exp)
            db.session.commit()
            flash('ವಹಿವಾಟು ದಾಖಲಾಗಿದೆ! Transaction recorded.', 'success')

    transactions = Expense.query.filter_by(user_id=user.id).order_by(Expense.date.desc()).all()
    total_income = sum(t.amount for t in transactions if t.transaction_type == 'Income')
    total_expense = sum(t.amount for t in transactions if t.transaction_type == 'Expense')
    net_profit = total_income - total_expense

    # Category breakdown for charts
    categories = {}
    for t in transactions:
        if t.transaction_type == 'Expense':
            categories[t.category] = categories.get(t.category, 0) + t.amount

    return render_template(
        'expense_tracker.html',
        transactions=transactions,
        total_income=total_income,
        total_expense=total_expense,
        net_profit=net_profit,
        categories=categories
    )


@app.route('/expense/delete/<int:exp_id>', methods=['POST'])
@login_required
def delete_expense(exp_id):
    exp = Expense.query.get_or_404(exp_id)
    if exp.user_id == session['user_id']:
        db.session.delete(exp)
        db.session.commit()
        flash('ವಹಿವಾಟು ಅಳಿಸಲಾಗಿದೆ. Transaction deleted.', 'info')
    return redirect(url_for('expense_tracker'))


# -----------------------------------------------------------------------------
# 16. USER PROFILE
# -----------------------------------------------------------------------------
@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    user = db.session.get(User, session['user_id'])
    prof = user.profile

    if request.method == 'POST':
        user.full_name = request.form.get('full_name', user.full_name)
        user.preferred_language = request.form.get('preferred_language', user.preferred_language)
        session['lang'] = user.preferred_language

        if prof:
            prof.district = request.form.get('district', prof.district)
            prof.taluk = request.form.get('taluk', prof.taluk)
            prof.village = request.form.get('village', prof.village)
            prof.landholding_acres = float(request.form.get('landholding_acres', prof.landholding_acres))
            prof.primary_crops = request.form.get('primary_crops', prof.primary_crops)
            prof.irrigation_source = request.form.get('irrigation_source', prof.irrigation_source)

        db.session.commit()
        flash('ಪ್ರೊಫೈಲ್ ಯಶಸ್ವಿಯಾಗಿ ನವೀಕರಿಸಲಾಗಿದೆ! Profile updated successfully.', 'success')

    return render_template('profile.html', user=user, profile=prof)


# -----------------------------------------------------------------------------
# 17. ADMIN DASHBOARD
# -----------------------------------------------------------------------------
@app.route('/admin')
@admin_required
def admin_dashboard():
    total_users = User.query.count()
    total_scans = DiseaseScan.query.count()
    total_posts = CommunityPost.query.count()
    total_schemes = GovernmentScheme.query.count()

    users = User.query.order_by(User.created_at.desc()).limit(10).all()
    recent_scans = DiseaseScan.query.order_by(DiseaseScan.created_at.desc()).limit(8).all()

    return render_template(
        'admin.html',
        total_users=total_users,
        total_scans=total_scans,
        total_posts=total_posts,
        total_schemes=total_schemes,
        users=users,
        recent_scans=recent_scans
    )


# -----------------------------------------------------------------------------
# 18. NOTIFICATION API
# -----------------------------------------------------------------------------
@app.route('/api/notification/read/<int:note_id>', methods=['POST'])
@login_required
def mark_notification_read(note_id):
    note = Notification.query.get_or_404(note_id)
    if note.user_id == session['user_id']:
        note.is_read = True
        db.session.commit()
    return jsonify({"success": True})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
