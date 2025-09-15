#!/bin/bash

# Script de inicio para Docker
set -e

echo "🐳 Iniciando aplicación Flask en Docker..."

# Esperar a que la base de datos esté disponible
echo "⏳ Esperando conexión a la base de datos..."
python -c "
import time
import pyodbc
import os

max_attempts = 30
attempt = 0

while attempt < max_attempts:
    try:
        db_host = os.getenv('DB_HOST', 'host.docker.internal')
        db_port = os.getenv('DB_PORT', '1433')
        db_name = os.getenv('DB_NAME', 'NeptunoMedicalAutomatico')
        db_user = os.getenv('DB_USER', 'sa')
        db_password = os.getenv('DB_PASSWORD', 'M@st3r2023')
        
        connection_string = (
            f'DRIVER={{ODBC Driver 17 for SQL Server}};'
            f'SERVER={db_host},{db_port};'
            f'DATABASE={db_name};'
            f'UID={db_user};'
            f'PWD={db_password};'
            f'TrustServerCertificate=yes;'
        )
        
        conn = pyodbc.connect(connection_string)
        conn.close()
        print('✅ Conexión a la base de datos exitosa!')
        break
    except Exception as e:
        attempt += 1
        print(f'❌ Intento {attempt}/{max_attempts} falló: {e}')
        if attempt < max_attempts:
            time.sleep(2)
        else:
            print('❌ No se pudo conectar a la base de datos después de 30 intentos')
            exit(1)
"

# Ejecutar migraciones de base de datos si es necesario
echo "🔄 Verificando estructura de base de datos..."
python -c "
from app import create_app, db
app = create_app()
with app.app_context():
    try:
        db.create_all()
        print('✅ Estructura de base de datos verificada')
    except Exception as e:
        print(f'⚠️  Error al verificar estructura: {e}')
"

# Iniciar la aplicación
echo "🚀 Iniciando aplicación Flask..."
exec "$@"
