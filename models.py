# models.py - Database Models for KRISHI MITRA 360°
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='farmer')  # 'farmer', 'admin', 'expert'
    preferred_language = db.Column(db.String(10), default='kn')  # 'kn', 'en', 'hi'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = db.relationship('FarmerProfile', backref='user', uselist=False, cascade='all, delete-orphan')
    farms = db.relationship('Farm', backref='user', cascade='all, delete-orphan')
    recommendations = db.relationship('CropRecommendation', backref='user', cascade='all, delete-orphan')
    scans = db.relationship('DiseaseScan', backref='user', cascade='all, delete-orphan')
    tasks = db.relationship('FarmingTask', backref='user', cascade='all, delete-orphan')
    livestock = db.relationship('Livestock', backref='user', cascade='all, delete-orphan')
    expenses = db.relationship('Expense', backref='user', cascade='all, delete-orphan')
    posts = db.relationship('CommunityPost', backref='author', cascade='all, delete-orphan')
    replies = db.relationship('CommunityReply', backref='author', cascade='all, delete-orphan')
    notifications = db.relationship('Notification', backref='user', cascade='all, delete-orphan')
    soil_records = db.relationship('SoilRecord', backref='user', cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class FarmerProfile(db.Model):
    __tablename__ = 'farmer_profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    district = db.Column(db.String(80), default='Mandya')
    taluk = db.Column(db.String(80), default='Maddur')
    village = db.Column(db.String(80), default='Shivapura')
    landholding_acres = db.Column(db.Float, default=3.5)
    primary_crops = db.Column(db.String(200), default='Ragi, Paddy, Sugarcane')
    farming_type = db.Column(db.String(50), default='Integrated / Mixed')
    irrigation_source = db.Column(db.String(50), default='Canal & Borewell')
    kisan_credit_card = db.Column(db.Boolean, default=True)
    soil_health_card = db.Column(db.Boolean, default=True)


class Farm(db.Model):
    __tablename__ = 'farms'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    farm_name = db.Column(db.String(100), default='Bhoomi Kshetra 1')
    land_size_acres = db.Column(db.Float, default=3.5)
    survey_number = db.Column(db.String(50), default='74/2A')
    soil_type = db.Column(db.String(50), default='Red Loamy')
    water_source = db.Column(db.String(50), default='Canal & Borewell')
    latitude = db.Column(db.Float, default=12.5244)
    longitude = db.Column(db.Float, default=76.8958)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class CropRecommendation(db.Model):
    __tablename__ = 'crop_recommendations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    soil_type = db.Column(db.String(50), nullable=False)
    soil_ph = db.Column(db.Float, nullable=False)
    n_value = db.Column(db.Float, nullable=True)
    p_value = db.Column(db.Float, nullable=True)
    k_value = db.Column(db.Float, nullable=True)
    land_size = db.Column(db.Float, nullable=False)
    season = db.Column(db.String(30), nullable=False)
    water_availability = db.Column(db.String(30), nullable=False)
    recommendations_json = db.Column(db.Text, nullable=False)  # JSON with top crops & metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class DiseaseScan(db.Model):
    __tablename__ = 'disease_scans'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    crop_name = db.Column(db.String(80), nullable=False)
    image_path = db.Column(db.String(255), nullable=False)
    detected_disease = db.Column(db.String(120), nullable=False)
    confidence_score = db.Column(db.Float, nullable=False)
    severity = db.Column(db.String(30), default='Moderate')  # Healthy, Mild, Moderate, Severe
    symptoms = db.Column(db.Text, nullable=True)
    chemical_treatment = db.Column(db.Text, nullable=True)
    organic_treatment = db.Column(db.Text, nullable=True)
    prevention_tips = db.Column(db.Text, nullable=True)
    expert_consulted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class WeatherRecord(db.Model):
    __tablename__ = 'weather_records'
    
    id = db.Column(db.Integer, primary_key=True)
    location = db.Column(db.String(80), nullable=False)
    district = db.Column(db.String(80), nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    rainfall_mm = db.Column(db.Float, default=0.0)
    weather_condition = db.Column(db.String(50), default='Clear')
    wind_speed = db.Column(db.Float, default=12.0)
    agricultural_advisory = db.Column(db.Text, nullable=True)
    is_live_api = db.Column(db.Boolean, default=True)
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)


class SoilRecord(db.Model):
    __tablename__ = 'soil_records'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    sample_name = db.Column(db.String(100), default='Main Field Plot A')
    soil_type = db.Column(db.String(50), nullable=False)
    ph_level = db.Column(db.Float, nullable=False)
    nitrogen = db.Column(db.Float, nullable=False)  # kg/ha
    phosphorus = db.Column(db.Float, nullable=False) # kg/ha
    potassium = db.Column(db.Float, nullable=False)  # kg/ha
    organic_carbon = db.Column(db.Float, default=0.55) # %
    recommended_amendments = db.Column(db.Text, nullable=True)
    test_date = db.Column(db.Date, default=datetime.utcnow().date)


class MarketPrice(db.Model):
    __tablename__ = 'market_prices'
    
    id = db.Column(db.Integer, primary_key=True)
    commodity = db.Column(db.String(80), nullable=False)
    commodity_kannada = db.Column(db.String(80), nullable=True)
    mandi_name = db.Column(db.String(100), nullable=False)
    district = db.Column(db.String(80), nullable=False)
    min_price = db.Column(db.Float, nullable=False)
    max_price = db.Column(db.Float, nullable=False)
    modal_price = db.Column(db.Float, nullable=False)
    price_date = db.Column(db.Date, default=datetime.utcnow().date)
    price_trend = db.Column(db.String(20), default='stable')  # 'up', 'down', 'stable'
    source_label = db.Column(db.String(100), default='Karnataka APMC Benchmark')


class FarmingTask(db.Model):
    __tablename__ = 'farming_tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    crop = db.Column(db.String(80), nullable=True)
    task_type = db.Column(db.String(50), default='General')  # 'Sowing', 'Fertilizer', 'Irrigation', 'Harvest', 'Pest Control', 'Weeding'
    due_date = db.Column(db.Date, nullable=False)
    priority = db.Column(db.String(20), default='Medium')  # 'High', 'Medium', 'Low'
    is_completed = db.Column(db.Boolean, default=False)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Livestock(db.Model):
    __tablename__ = 'livestock'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    tag_id = db.Column(db.String(50), nullable=False)
    animal_type = db.Column(db.String(50), nullable=False)  # 'Cattle', 'Buffalo', 'Goat', 'Sheep', 'Poultry'
    breed = db.Column(db.String(80), nullable=False)
    age_months = db.Column(db.Integer, default=36)
    health_status = db.Column(db.String(30), default='Healthy')
    daily_milk_litres = db.Column(db.Float, default=0.0)
    last_vaccination_date = db.Column(db.Date, nullable=True)
    next_vaccination_date = db.Column(db.Date, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Expense(db.Model):
    __tablename__ = 'expenses'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    transaction_type = db.Column(db.String(20), nullable=False)  # 'Expense', 'Income'
    category = db.Column(db.String(50), nullable=False)  # 'Seeds', 'Fertilizer', 'Pesticides', 'Labour', 'Machinery Rental', 'Irrigation', 'Crop Sale', 'Milk Sale', 'Subsidy'
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow().date)
    crop_or_activity = db.Column(db.String(100), default='General Farm')
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class CommunityPost(db.Model):
    __tablename__ = 'community_posts'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), default='Crops & Seeds')
    image_path = db.Column(db.String(255), nullable=True)
    likes_count = db.Column(db.Integer, default=0)
    is_expert_answered = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    replies = db.relationship('CommunityReply', backref='post', cascade='all, delete-orphan')


class CommunityReply(db.Model):
    __tablename__ = 'community_replies'
    
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('community_posts.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    is_expert_reply = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Notification(db.Model):
    __tablename__ = 'notifications'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    message = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(30), default='general')  # 'weather', 'task', 'market', 'disease', 'scheme'
    is_read = db.Column(db.Boolean, default=False)
    link_url = db.Column(db.String(200), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class GovernmentScheme(db.Model):
    __tablename__ = 'government_schemes'
    
    id = db.Column(db.Integer, primary_key=True)
    scheme_name = db.Column(db.String(150), nullable=False)
    scheme_name_kannada = db.Column(db.String(150), nullable=True)
    category = db.Column(db.String(50), default='Direct Benefit')  # 'Direct Benefit', 'Irrigation', 'Insurance', 'Credit', 'Organic Farming', 'Machinery'
    description = db.Column(db.Text, nullable=False)
    eligibility = db.Column(db.Text, nullable=False)
    benefits = db.Column(db.Text, nullable=False)
    required_documents = db.Column(db.Text, nullable=False)
    official_link = db.Column(db.String(255), nullable=False)
    application_portal = db.Column(db.String(100), default='Seva Sindhu / Fruit Portal')
