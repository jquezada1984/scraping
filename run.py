import os
from app import create_app

# Crear la aplicación Flask
app = create_app()

if __name__ == '__main__':
    # Obtener configuración de entorno
    env = os.getenv('FLASK_ENV', 'development')
    debug = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # Ejecutar la aplicación
    app.run(
        debug=debug,
        host='0.0.0.0',
        port=5000
    ) 