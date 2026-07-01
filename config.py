import os

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-change-in-production'
    
    # Supported languages
    LANGUAGES = {
        'en': 'English',
        'hi': 'हिन्दी',
        'kn': 'ಕನ್ನಡ',  # Added Kannada
        'te': 'తెలుగు',
        'ta': 'தமிழ்',
        'ml': 'മലയാളം'  # Added Malayalam
    }
    
    # Language flags (optional)
    LANGUAGE_FLAGS = {
        'en': 'us.png',
        'hi': 'in.png',
        'kn': 'in.png',  # Kannada uses Indian flag
        'te': 'in.png',
        'ta': 'in.png',
        'ml': 'in.png'   # Malayalam uses Indian flag
    }
    
    # Model configuration
    MODEL_PATH = 'models/crop_model.pkl'
    FEATURE_COLUMNS = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    
    # File upload settings
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf', 'csv', 'xlsx', 'xls'}
    
    # Database settings (if using database)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///crop_system.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    SECRET_KEY = os.environ.get('SECRET_KEY')

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}