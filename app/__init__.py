from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os
from config import config

# Cargar variables de entorno
load_dotenv('.env')

# Inicializar extensiones
db = SQLAlchemy()

def create_app():
    """Factory function para crear la aplicación Flask"""
    app = Flask(__name__)
    
    # Configuración básica
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-change-in-production')
    
    # Configuración de la base de datos SQL Server desde config.py
    app.config.from_object(config['development'])
    
    # Inicializar extensiones
    db.init_app(app)
    
    # Registrar blueprints
    from app.routes import main_bp
    app.register_blueprint(main_bp)
    
    # Registrar filtros personalizados
    from app.filters import register_filters
    register_filters(app)
    
    # Crear tablas de base de datos (si no existen)
    with app.app_context():
        try:
            db.create_all()
            print("✅ Base de datos inicializada correctamente")
        except Exception as e:
            print(f"⚠️  Advertencia al inicializar base de datos: {e}")
            print("   Las tablas pueden ya existir o haber un problema de conexión")
    
    return app 