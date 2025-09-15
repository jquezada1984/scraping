import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv('.env')

class Config:
    """Configuración base de la aplicación"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key-change-in-production')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración de la base de datos SQL Server con autenticación SQL Server
    # Para instancias nombradas, usar el formato correcto
    db_host = os.getenv('DB_HOST', 'localhost')
    db_port = os.getenv('DB_PORT', '1433')
    db_name = os.getenv('DB_NAME', 'NeptunoMedicalAutomatico')
    db_user = os.getenv('DB_USER', 'sa')
    db_password = os.getenv('DB_PASSWORD', '')
    
    # Construir la cadena de conexión SQLAlchemy
    # Escapar caracteres especiales en la contraseña
    import urllib.parse
    db_password_escaped = urllib.parse.quote_plus(db_password)
    
    SQLALCHEMY_DATABASE_URI = (
        f"mssql+pyodbc://{db_user}:{db_password_escaped}@{db_host}:{db_port}/{db_name}?"
        f"driver=ODBC+Driver+17+for+SQL+Server&"
        f"TrustServerCertificate=yes&"
        f"autocommit=true"
    )

class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True
    FLASK_ENV = 'development'

class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    FLASK_ENV = 'production'

# Configuración por defecto
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
} 