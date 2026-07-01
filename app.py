from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file, session, g
from flask_babel import gettext as _
import os
import pandas as pd
import numpy as np
import joblib
import json
import pickle
import qrcode
import io
from datetime import datetime, timedelta
from werkzeug.utils import secure_filename
import traceback
from config import config
from translations import translate
from utils.land_calculator import LandMeasurementSystem
from utils.marketplace_api import MarketplaceIntegration
from utils.karnataka_advisor import KarnatakaCropAdvisor

# Initialize Flask app FIRST
app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Load configuration from config.py
app.config.from_object(config)

# IMPORTANT: Set a secret key for sessions
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'

# Language configuration - DICTIONARY with names
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'csv', 'xlsx', 'xls'}
app.config['BABEL_DEFAULT_LOCALE'] = 'en'
app.config['BABEL_DEFAULT_TIMEZONE'] = 'UTC'
app.config['LANGUAGES'] = {
    'en': 'English',
    'kn': 'ಕನ್ನಡ',
    'ta': 'தமிழ்',
    'te': 'తెలుగు',
    'hi': 'हिंदी',
    'ml': 'മലയാളം'
}

app.config['LANGUAGE_FLAGS'] = {
    'en': 'us.png',
    'kn': 'in.png',
    'ta': 'in.png',
    'te': 'in.png',
    'hi': 'in.png',
    'ml': 'in.png'
}

class Config:
    LANGUAGE_FLAGS = {
        'en': 'us.png',
        'kn': 'in.png',
        'ta': 'in.png',
        'te': 'in.png',
        'hi': 'in.png',
        'ml': 'in.png'
    }

# Initialize Babel AFTER app is configured
from flask_babel import Babel, _
babel = Babel(app)

# Initialize advisor
karnataka_crop_advisor = KarnatakaCropAdvisor()

# Initialize other systems
land_system = LandMeasurementSystem()
marketplace = MarketplaceIntegration()

# Configure Babel
@babel.localeselector
def get_locale():
    # 1. Try to get language from URL parameter
    lang = request.args.get('lang')
    if lang and lang in app.config['LANGUAGES']:
        session['language'] = lang
        return lang
    
    # 2. Try to get language from session
    if 'language' in session:
        lang = session['language']
        if lang in app.config['LANGUAGES']:
            return lang
    
    # 3. Default to English
    return 'en'

# Before each request - initialize g variables
@app.before_request
def before_request():
    # Ensure language is set in session
    if 'language' not in session:
        session['language'] = get_locale()

    # Set up translation function in g
    g.translate = _
    
    g.current_language = session.get('language', 'en')
    g.available_languages = app.config['LANGUAGES']


# Create necessary directories
for folder in ['uploads', 'models', 'static/flags']:
    os.makedirs(folder, exist_ok=True)

# Global variables
model = None
feature_columns = app.config.get('FEATURE_COLUMNS', ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])

def get_user_predictions(user_id):
    """Mock function to get user's recent predictions"""
    return [
        {'date': '2024-12-01', 'crop': 'Rice', 'confidence': 92.5},
        {'date': '2024-11-28', 'crop': 'Wheat', 'confidence': 87.3},
        {'date': '2024-11-25', 'crop': 'Maize', 'confidence': 78.9},
        {'date': '2024-11-20', 'crop': 'Cotton', 'confidence': 85.6},
        {'date': '2024-11-18', 'crop': 'Sugarcane', 'confidence': 90.2},
    ]

def get_land_analysis_history(user_id):
    """Mock function to get land analysis history"""
    return [
        {'date': '2024-12-01', 'area': '2.5 hectares', 'soil_score': 85, 'crop': 'Rice'},
        {'date': '2024-11-25', 'area': '1.8 hectares', 'soil_score': 72, 'crop': 'Wheat'},
    ]

def get_price_alerts(user_id):
    """Mock function to get price alerts"""
    return [
        {'crop': 'Tomato', 'price': 45, 'change': '+15%', 'alert': 'Price increased'},
        {'crop': 'Potato', 'price': 22, 'change': '-8%', 'alert': 'Price decreased'},
    ]

def load_model():
    """Load the trained ML model"""
    global model
    try:
        model_path = app.config.get('MODEL_PATH', 'models/crop_model.pkl')
        if os.path.exists(model_path):
            model = joblib.load(model_path)
            print(f"✓ Model loaded from {model_path}")
        else:
            print(f"⚠ Creating dummy model at {model_path}")
            from sklearn.ensemble import RandomForestClassifier
            model = RandomForestClassifier(n_estimators=10, random_state=42)
            
            # Create realistic training data
            np.random.seed(42)
            n_samples = 200
            X_dummy = np.random.rand(n_samples, len(feature_columns))
            
            # Scale features realistically
            X_dummy[:, 0] = X_dummy[:, 0] * 150  # N: 0-150
            X_dummy[:, 1] = X_dummy[:, 1] * 100  # P: 0-100
            X_dummy[:, 2] = X_dummy[:, 2] * 100  # K: 0-100
            X_dummy[:, 3] = X_dummy[:, 3] * 20 + 15  # Temperature: 15-35°C
            X_dummy[:, 4] = X_dummy[:, 4] * 40 + 50  # Humidity: 50-90%
            X_dummy[:, 5] = X_dummy[:, 5] * 3 + 5.5  # pH: 5.5-8.5
            X_dummy[:, 6] = X_dummy[:, 6] * 400 + 100  # Rainfall: 100-500mm
            
            # Create labels
            y_dummy = []
            for i in range(n_samples):
                n, p, k, temp, hum, ph, rain = X_dummy[i]
                
                if 20 <= temp <= 30 and rain > 200 and ph >= 5.5:
                    y_dummy.append('Rice')
                elif 15 <= temp <= 25 and 100 <= rain <= 200:
                    y_dummy.append('Wheat')
                elif 22 <= temp <= 32 and rain > 150:
                    y_dummy.append('Maize')
                elif temp > 25 and rain < 200:
                    y_dummy.append('Cotton')
                elif temp > 20 and rain > 300:
                    y_dummy.append('Sugarcane')
                elif ph > 7:
                    y_dummy.append('Barley')
                else:
                    y_dummy.append('Soybean')
            
            model.fit(X_dummy, y_dummy)
            joblib.dump(model, model_path)
            print("✓ Dummy model created and saved")
            
    except Exception as e:
        print(f"✗ Error loading model: {e}")
        model = None

# Load model at startup
load_model()

def allowed_file(filename):
    """Check if file extension is allowed"""
    allowed = app.config.get('ALLOWED_EXTENSIONS', {'csv', 'xlsx', 'xls'})
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed

# Before each request
@app.before_request
def before_request():
    # Language settings
    try:
        g.current_lang = get_locale()
    except:
        g.current_lang = 'en'
    
    g.languages = app.config['LANGUAGES']
    
    # Add flags (create flags folder in static/)
    flags = {
        'en': 'us.png', 'hi': 'in.png', 'kn': 'in.png', 
        'ta': 'in.png', 'te': 'in.png', 'ml': 'in.png'
    }
    g.language_flag = flags.get(g.current_lang, 'us.png')
    
    # Translation helper
    if hasattr(translate, '__call__'):
        g.translate = lambda key: translate(key, g.current_lang)
    else:
        g.translate = lambda key: key

# Routes
 
@app.route('/set_language/<lang>')
def set_language(lang):
    """Set language preference"""
    if lang in app.config['LANGUAGES']:
        session['language'] = lang
        lang_name = app.config['LANGUAGES'][lang]
        flash(f"Language changed to {lang_name}", 'success')
    return redirect(request.referrer or url_for('index'))

# Language switching route
@app.route('/change_language/<lang_code>')
def change_language(lang_code):
    if lang_code in app.config['LANGUAGES']:
        session['language'] = lang_code
        flash(_('Language changed to') + ' ' + app.config['LANGUAGES'][lang_code], 'success')
    else:
        flash(_('Invalid language code'), 'error')
    return redirect(request.referrer or url_for('index'))

# Make _() available in all templates
@app.context_processor
def inject_template_vars():
    return {
        'current_year': datetime.now().year,
        'get_language_name': lambda code: app.config['LANGUAGES'].get(code, 'English'),
    }

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Enhanced dashboard"""
    if 'logged_in' not in session:
        flash('Please login first', 'warning')
        return redirect(url_for('login'))

    crop_stats = {
        'Rice': 35,
        'Wheat': 25,
        'Maize': 20,
        'Cotton': 15,
        'Sugarcane': 15,
        'Soybean': 10,
        'Barley': 8,
        'Groundnut': 15   
    }
    
    month_names = {
        'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        'hi': ['जनवरी', 'फरवरी', 'मार्च', 'अप्रैल', 'मई', 'जून'],
        'te': ['జనవరి', 'ఫిబ్రవరి', 'మార్చి', 'ఏప్రిల్', 'మే', 'జూన్'],
        'ta': ['ஜனவரி', 'பிப்ரவரி', 'மார்ச்', 'ஏப்ரல்', 'மே', 'ஜூன்'],
        'kn': ['ಜನವರಿ', 'ಫೆಬ್ರವರಿ', 'ಮಾರ್ಚ್', 'ಏಪ್ರಿಲ್', 'ಮೇ', 'ಜೂನ್']
    }
    
    monthly_data = {
        'months': month_names.get(g.current_lang, month_names['en']),
        'predictions': [150, 138, 146, 153, 185, 193, 200, 210, 220, 230, 240, 250]
    }
    
    user_id = session.get('user_id', 'default_user')
    user_predictions = get_user_predictions(user_id)
    
    marketplace_stats = {
        'total_listings': 1245,
        'active_offers': 89,
        'price_alerts': 3,
        'watchlist_items': 7
    }
    
    land_history = get_land_analysis_history(user_id)
    price_alerts = get_price_alerts(user_id)
    
    return render_template('dashboard.html',
                         crop_stats=crop_stats,
                         monthly_data=monthly_data,  
                         user_predictions=user_predictions[:5],
                         marketplace_stats=marketplace_stats,
                         land_history=land_history,
                         price_alerts=price_alerts)

@app.route('/karnataka_advisor_page')
def karnataka_advisor_page():
    """Karnataka-specific advisory page"""
    try:
        karnataka_districts = {
            'Bangalore': 'Bangalore Urban',
            'Mysore': 'Mysuru', 
            'Belgaum': 'Belagavi',
            'Gulbarga': 'Kalaburagi',
            'Bijapur': 'Vijayapura',
            'Raichur': 'Raichur',
            'Dharwad': 'Dharwad',
            'Shimoga': 'Shivamogga',
            'Tumkur': 'Tumakuru',
            'Hassan': 'Hassan',
            'Mandya': 'Mandya',
            'Kolar': 'Kolar',
            'Chikmagalur': 'Chikmagalur',
            'Udupi': 'Udupi',
            'Dakshina Kannada': 'Mangalore',
            'Chamrajnagara': 'Chamarajanagara'
        }
        
        soil_types = ['Black', 'Red', 'Laterite', 'Alluvial', 'Sandy', 'Clayey']
        seasons = ['Monsoon', 'Winter', 'Summer', 'Whole Year']
        
        flash('Welcome to Karnataka Crop Advisor', 'info')
        
        return render_template('karnataka_advisor.html', 
                              districts=karnataka_districts,
                              soil_types=soil_types,
                              seasons=seasons)
    except Exception as e:
        flash(f'Error loading advisor: {str(e)}', 'danger')
        return redirect(url_for('dashboard'))

@app.route('/get_karnataka_advice', methods=['POST'])
def get_karnataka_advice():
    """Process Karnataka advisory form"""
    try:
        district = request.form.get('district')
        soil_type = request.form.get('soil_type')
        season = request.form.get('season')
        rainfall = float(request.form.get('rainfall', 500))
        
        # Use the karnataka_crop_advisor object for recommendations
        recommendations = karnataka_crop_advisor.get_district_crops(district)
        
        # If no recommendations from advisor, use fallback
        if not recommendations:
            recommendations = get_karnataka_recommendations(district, soil_type, season, rainfall)
        
        flash('Your recommendations are ready!', 'success')
        
        return render_template('karnataka_results.html',
                             district=district,
                             soil_type=soil_type,
                             season=season,
                             rainfall=rainfall,
                             recommendations=recommendations)
    except Exception as e:
        flash(f'Error generating recommendations: {str(e)}', 'danger')
        return redirect(url_for('karnataka_advisor_page'))

def get_karnataka_recommendations(district, soil_type, season, rainfall):
    """Generate crop recommendations for Karnataka"""
    recommendations = {
        'suitable_crops': [],
        'fertilizer': 'NPK 10:26:26',
        'irrigation': 'Weekly irrigation recommended',
        'tips': ['Test soil before planting', 'Use organic manure']
    }
    
    crop_db = {
        'Black': {
            'Monsoon': ['Cotton', 'Soybean', 'Groundnut', 'Maize'],
            'Winter': ['Wheat', 'Gram', 'Sunflower'],
            'Summer': ['Watermelon', 'Cucumber', 'Vegetables']
        },
        'Red': {
            'Monsoon': ['Ragi', 'Groundnut', 'Maize'],
            'Winter': ['Wheat', 'Barley', 'Mustard'],
            'Summer': ['Tomato', 'Chilli', 'Onion']
        },
    }
    
    if soil_type in crop_db and season in crop_db[soil_type]:
        recommendations['suitable_crops'] = crop_db[soil_type][season]
    
    return recommendations

@app.route('/land-measurement', methods=['GET', 'POST'])
def land_measurement():
    """Land measurement analysis page"""
    if request.method == 'POST':
        try:
            length = float(request.form.get('length', 0))
            width = float(request.form.get('width', 0))
            unit = request.form.get('unit', 'meters')
            
            # Convert to square meters
            if unit == 'feet':
                length *= 0.3048
                width *= 0.3048
            elif unit == 'yards':
                length *= 0.9144
                width *= 0.9144
            
            area_sq_m = length * width
            
            # Get soil data
            soil_data = {
                'ph': float(request.form.get('ph', 7)),
                'nitrogen': float(request.form.get('nitrogen', 0)),
                'phosphorus': float(request.form.get('phosphorus', 0)),
                'potassium': float(request.form.get('potassium', 0)),
                'organic_matter': float(request.form.get('organic_matter', 0)),
                'moisture': float(request.form.get('moisture', 0))
            }
            
            # Analyze soil
            soil_analysis = land_system.soil_health_assessment(soil_data)
            
            # Get crop type for irrigation plan
            crop_type = request.form.get('crop_type', 'Wheat')
            climate_data = {
                'rainfall': float(request.form.get('rainfall', 500)),
                'temperature': float(request.form.get('temperature', 25))
            }
            
            irrigation_plan = land_system.irrigation_plan(area_sq_m/10000, crop_type, climate_data)
            
            return render_template('land_results.html',
                                 area_sq_m=area_sq_m,
                                 area_hectares=area_sq_m/10000,
                                 area_acres=area_sq_m/4046.86,
                                 soil_analysis=soil_analysis,
                                 irrigation_plan=irrigation_plan,
                                 crop_type=crop_type,
                                 climate_data=climate_data)
            
        except Exception as e:
            return render_template('land_measurement.html', 
                                 error=f"Error processing form: {str(e)}")
    
    return render_template('land_measurement.html')

@app.route('/api/calculate-area-gps', methods=['POST'])
def calculate_area_gps():
    """API endpoint for GPS-based area calculation"""
    try:
        data = request.get_json()
        coordinates = data.get('coordinates', [])
        
        if len(coordinates) < 3:
            return jsonify({'error': g.translate('Minimum 3 coordinates required')}), 400
        
        result = land_system.calculate_area(coordinates)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/soil-analysis', methods=['POST'])
def api_soil_analysis():
    """API endpoint for soil analysis"""
    try:
        soil_data = request.get_json()
        result = land_system.soil_health_assessment(soil_data)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    """Prediction form"""
    feature_columns = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    if request.method == 'POST':
        try:
            features = []
            for col in feature_columns:
                value = request.form.get(col, 0)
                try:
                    features.append(float(value))
                except:
                    features.append(0.0)
            
            if model:
                features_array = np.array(features).reshape(1, -1)
                prediction = model.predict(features_array)[0]
                
                try:
                    proba = model.predict_proba(features_array)
                    probability = np.max(proba) * 100
                except:
                    probability = 85.0
                
                crop_descriptions = {
                    'Rice': g.translate('Rice description'),
                    'Wheat': g.translate('Wheat description'),
                    'Maize': g.translate('Maize description'),
                    'Cotton': g.translate('Cotton description'),
                    'Sugarcane': g.translate('Sugarcane description'),
                    'Soybean': g.translate('Soyabean is a protein-rich crop.'),
                    'Barley': g.translate('Barley grows in cooler climates.'),
                    'Groundnut': g.translate('Groundnut requires warm climate.')
                }
                
                crop_info = crop_descriptions.get(prediction, f"{prediction} is a suitable crop for your conditions.")
                
                return render_template('results.html', 
                                     prediction=g.translate(prediction),
                                     probability=round(probability, 2),
                                     features=dict(zip(feature_columns, features)),
                                     crop_info=crop_info)
            else:
                flash(g.translate('Model not loaded'), 'error')
                
        except Exception as e:
            flash(f"{g.translate('Prediction error')} {str(e)}", 'error')
    
    return render_template('predict.html', feature_columns=feature_columns, title =g.translate('Crop Prediction'))

@app.route('/predict_batch', methods=['GET', 'POST'])
def predict_batch():
    """Batch prediction from CSV file"""
    if request.method == 'GET':
        return render_template('predict_batch.html', feature_columns=feature_columns)
    
    # Handle POST request
    if 'file' not in request.files:  # Changed from 'csv_file' to 'file'
        flash(g.translate('No file uploaded'), 'error')
        return redirect(request.url)
    
    file = request.files['file']  # Changed from 'csv_file' to 'file'
    if file.filename == '':
        flash(g.translate('No file selected'), 'error')
        return redirect(request.url)
    
    try:
        # Check file extension
        filename = secure_filename(file.filename)
        file_extension = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
        
        if file_extension == 'csv':
            # Read CSV
            df = pd.read_csv(file)
        elif file_extension in ['xlsx', 'xls']:
            # Read Excel
            df = pd.read_excel(file)
        else:
            flash(g.translate('Invalid file type. Please upload CSV or Excel file.'), 'error')
            return redirect(request.url)
        
        # Simple validation
        if len(df) == 0:
            flash(g.translate('File is empty'), 'error')
            return redirect(request.url)
        
        # Check if all required columns are present
        missing_columns = [col for col in feature_columns if col not in df.columns]
        if missing_columns:
            flash(g.translate('Missing columns:') + f" {', '.join(missing_columns)}", 'error')
            return redirect(request.url)
        
        # Make predictions if model exists
        predictions = []
        if model:
            for i, row in df.iterrows():
                try:
                    # Extract features
                    features = []
                    for col in feature_columns:
                        try:
                            features.append(float(row[col]))
                        except:
                            features.append(0.0)
                    
                    features_array = np.array(features).reshape(1, -1)
                    prediction = model.predict(features_array)[0]
                    
                    # Get probability if available
                    try:
                        proba = model.predict_proba(features_array)
                        probability = np.max(proba) * 100
                    except:
                        probability = 85.0
                    
                    predictions.append({
                        'row': i + 1,
                        'features': {col: row[col] for col in feature_columns if col in df.columns},
                        'prediction': g.translate(prediction),
                        'confidence': round(probability, 2),
                        'original_prediction': prediction
                    })
                except Exception as e:
                    predictions.append({
                        'row': i + 1,
                        'error': str(e),
                        'features': {col: row[col] for col in feature_columns if col in df.columns}
                    })
        else:
            # Mock predictions if model not loaded
            for i, row in df.iterrows():
                predictions.append({
                    'row': i + 1,
                    'features': {col: row[col] for col in feature_columns if col in df.columns},
                    'prediction': g.translate('Wheat' if i % 2 == 0 else 'Rice'),
                    'confidence': 85 + (i % 15),
                    'original_prediction': 'Wheat' if i % 2 == 0 else 'Rice'
                })
        
        return render_template('batch_results.html',
                             filename=file.filename,
                             predictions=predictions,
                             row_count=len(df),
                             feature_columns=feature_columns)
        
    except Exception as e:
        flash(f"{g.translate('Error processing file:')} {str(e)}", 'error')
        return redirect(request.url)


    
@app.route('/marketplace')
def marketplace_home():
    """Marketplace homepage"""
    # Check if marketplace exists
    if not hasattr(marketplace, 'categories'):
        categories = ['crops', 'seeds', 'fertilizers', 'equipment', 'tools', 'services']
    else:
        categories = marketplace.categories
    
    # Get featured products or use sample data
    try:
        if hasattr(marketplace, 'get_product_listings'):
            featured_products = marketplace.get_product_listings()[:6]
        else:
            featured_products = []
    except:
        featured_products = []
    
    # Sample data for initial display
    sample_crops = [
        {
            'id': 1,
            'name': 'Premium Wheat',
            'category': 'crops',
            'description': 'Freshly harvested wheat with 14% moisture content. Good for milling.',
            'price': 2200,
            'quantity': 500,
            'unit': 'quintal',
            'location': 'Punjab',
            'grade': 'A',
            'image': 'https://via.placeholder.com/300x200?text=Wheat',
            'rating': 4,
            'reviews': 24
        },
        {
            'id': 2,
            'name': 'Basmati Rice',
            'category': 'crops',
            'description': 'Aromatic basmati rice, premium quality, export grade.',
            'price': 4500,
            'quantity': 200,
            'unit': 'quintal',
            'location': 'Haryana',
            'grade': 'Premium',
            'image': 'https://via.placeholder.com/300x200?text=Rice',
            'rating': 5,
            'reviews': 18
        },
        {
            'id': 3,
            'name': 'Cotton',
            'category': 'crops',
            'description': 'High-quality cotton with long staple length.',
            'price': 6800,
            'quantity': 100,
            'unit': 'quintal',
            'location': 'Gujarat',
            'grade': 'B',
            'image': 'https://via.placeholder.com/300x200?text=Cotton',
            'rating': 4,
            'reviews': 12
        },
        {
            'id': 4,
            'name': 'Sugarcane',
            'category': 'crops',
            'description': 'Fresh sugarcane for juice and sugar production.',
            'price': 320,
            'quantity': 1000,
            'unit': 'ton',
            'location': 'Maharashtra',
            'grade': 'A',
            'image': 'https://via.placeholder.com/300x200?text=Sugarcane',
            'rating': 3,
            'reviews': 8
        },
        {
            'id': 5,
            'name': 'Maize',
            'category': 'crops',
            'description': 'Yellow maize for animal feed and industrial use.',
            'price': 1800,
            'quantity': 300,
            'unit': 'quintal',
            'location': 'Karnataka',
            'grade': 'B',
            'image': 'https://via.placeholder.com/300x200?text=Maize',
            'rating': 4,
            'reviews': 15
        },
        {
            'id': 6,
            'name': 'Soyabean Seeds',
            'category': 'seeds',
            'description': 'High-yield soybean seeds, certified quality.',
            'price': 5500,
            'quantity': 50,
            'unit': 'kg',
            'location': 'Madhya Pradesh',
            'grade': 'Certified',
            'image': 'https://via.placeholder.com/300x200?text=Soybean',
            'rating': 5,
            'reviews': 32
        }
    ]
    
    return render_template('marketplace.html', 
                         categories=categories,
                         products=featured_products,
                         sample_crops=sample_crops)

@app.route('/marketplace/products')
def marketplace_products():
    """Product listings with filters"""
    category = request.args.get('category', '')
    location = request.args.get('location', '')
    max_price = request.args.get('max_price', type=float)
    
    products = marketplace.get_product_listings(
        category=category if category != 'all' else None,
        location=location,
        max_price=max_price
    )
    
    return render_template('marketplace_listings.html',
                         products=products,
                         category=category,
                         location=location)

@app.route('/marketplace/crop-prices')
def crop_prices():
    """Crop price information"""
    crop_name = request.args.get('crop', 'Wheat')
    location = request.args.get('location', '')
    
    price_data = marketplace.get_crop_prices(crop_name, location)
    trends = marketplace.get_price_trends(crop_name)
    
    return render_template('crop_prices.html',
                         crop_name=crop_name,
                         price_data=price_data,
                         trends=trends,
                         location=location)

@app.route('/marketplace/calculate-profitability', methods=['POST'])
def calculate_profitability():
    """Calculate crop profitability"""
    crop_data = {
        'crop_name': request.form.get('crop_name'),
        'area': float(request.form.get('area', 1)),
        'expected_yield': float(request.form.get('expected_yield', 0)),
        'market_price': float(request.form.get('market_price', 0)),
        'seed_cost': float(request.form.get('seed_cost', 5000)),
        'fertilizer_cost': float(request.form.get('fertilizer_cost', 8000)),
        'labor_cost': float(request.form.get('labor_cost', 15000)),
        'irrigation_cost': float(request.form.get('irrigation_cost', 5000)),
        'pesticide_cost': float(request.form.get('pesticide_cost', 3000)),
        'equipment_cost': float(request.form.get('equipment_cost', 10000))
    }
    
    profitability = marketplace.calculate_profitability(crop_data)
    
    return render_template('profitability_results.html',
                         crop_data=crop_data,
                         profitability=profitability)

@app.route('/marketplace/post-listing', methods=['GET', 'POST'])
def post_listing():
    """Post a product listing"""
    if request.method == 'POST':
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        product_data = {
            'name': request.form.get('name'),
            'category': request.form.get('category'),
            'description': request.form.get('description'),
            'price': float(request.form.get('price', 0)),
            'quantity': float(request.form.get('quantity', 0)),
            'unit': request.form.get('unit'),
            'location': request.form.get('location'),
            'contact_info': request.form.get('contact_info'),
            'image_url': request.form.get('image_url', '')
        }
        
        result = marketplace.post_listing(product_data, session['user_id'])
        
        return render_template('listing_success.html', result=result)
    
    return render_template('post_listing.html', categories=marketplace.categories)

@app.route('/api/karnataka/district/<district_name>')
def get_district_data(district_name):
    """API endpoint for district data"""
    district_info = karnataka_crop_advisor.get_district_info(district_name)
    if district_info:
        return jsonify(district_info)
    return jsonify({'error': 'District not found'}), 404

@app.route('/api/karnataka/crop-zones/<crop_name>')
def get_crop_zones(crop_name):
    """API endpoint for crop zones"""
    zones = karnataka_crop_advisor.get_crop_zones(crop_name)
    return jsonify(zones)

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == 'admin' and password == 'admin123':
            session['logged_in'] = True
            session['username'] = username
            session['user_id'] = 1
            flash('Login successful', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        flash(f"{g.translate('Registration successful')} {username}!", 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    flash(g.translate('Logged out'), 'info')
    return redirect(url_for('index'))

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        features = [float(data.get(col, 0)) for col in feature_columns]
        
        if model:
            prediction = model.predict(np.array(features).reshape(1, -1))[0]
            
            try:
                probability = float(np.max(model.predict_proba(np.array(features).reshape(1, -1))) * 100)
            except:
                probability = 85.0
            
            return jsonify({
                'prediction': prediction,
                'confidence': probability,
                'translated_prediction': g.translate(prediction)
            })
        else:
            return jsonify({'error': 'Model not loaded'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/generate_qr')
def generate_qr():
    """Generate and serve QR code"""
    try:
        # Use your network IP for QR code
        app_url = "http://192.168.49.45:5000"  # CHANGE THIS
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        qr.add_data(app_url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        
        return send_file(img_bytes, mimetype='image/png')
        
    except Exception as e:
        print(f"QR Code Error: {e}")
        return jsonify({'error': str(e)}), 500
 

@app.route('/qr_code_page')
def qr_code_page():
    """QR code download page"""
    # Determine the current URL
    current_url = f"http://{request.host}"
    
    return render_template('qr_code.html', 
                          current_url=current_url,
                          local_url="http://127.0.0.1:5000")
@app.route('/qr-code')
def qr_scanner():
    """QR Code Scanner Page"""
    return render_template('qr_scanner.html')

@app.route('/debug_qr_info')
def debug_qr_info():
    """Debug QR code information"""
    info = {
        'request_host': request.host,
        'request_url': request.url,
        'qr_route': url_for('generate_qr'),
        'qr_available': 'qrcode' in globals(),
        'current_url': f"http://{request.host}"
    }
    return jsonify(info)
    
if __name__ == '__main__':
    print("=" * 70)
    print("🌱 CROP PREDICTION SYSTEM - MULTI-LANGUAGE EDITION")
    print("=" * 70)
    print(f"📚 Supported Languages: {len(app.config['LANGUAGES'])} languages")
    for code, name in app.config['LANGUAGES'].items():
        print(f"   • {code}: {name}")
    print("=" * 70)
    print("🌐 Access: http://127.0.0.1:5000")
    print("🔗 Language URLs:")
    for lang in app.config['LANGUAGES'].keys():
        print(f"   http://127.0.0.1:5000/set_language/{lang}")
    print("=" * 70)
    app.run(debug=True, host='0.0.0.0', port=5000)