#!/usr/bin/env python3
"""
Script para diagnosticar la conexión a SQL Server en el servidor
"""

import pyodbc
import os

def test_connection(host, port, database, user, password):
    """Probar conexión a SQL Server"""
    
    print(f"🔍 Probando conexión a:")
    print(f"   Host: {host}")
    print(f"   Puerto: {port}")
    print(f"   Base de datos: {database}")
    print(f"   Usuario: {user}")
    print(f"   Contraseña: {'*' * len(password)}")
    print()
    
    try:
        # Construir cadena de conexión
        connection_string = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={host},{port};"
            f"DATABASE={database};"
            f"UID={user};"
            f"PWD={password};"
            f"TrustServerCertificate=yes;"
        )
        
        print(f"📡 Cadena de conexión: {connection_string}")
        print()
        
        # Intentar conectar
        print("🔄 Conectando...")
        conn = pyodbc.connect(connection_string)
        
        # Probar consulta
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        version = cursor.fetchone()[0]
        
        print("✅ ¡Conexión exitosa!")
        print(f"📊 Versión de SQL Server: {version}")
        
        # Cerrar conexión
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
        return False

def main():
    """Función principal"""
    
    print("🔧 Diagnóstico de Conexión SQL Server")
    print("=" * 50)
    print()
    
    # Configuraciones a probar
    configs = [
        {
            "name": "localhost",
            "host": "localhost",
            "port": "1433",
            "database": "NeptunoMedicalAutomatico",
            "user": "sa",
            "password": "M@st3r2023"
        },
        {
            "name": "127.0.0.1",
            "host": "127.0.0.1",
            "port": "1433",
            "database": "NeptunoMedicalAutomatico",
            "user": "sa",
            "password": "M@st3r2023"
        }
    ]
    
    success = False
    
    for config in configs:
        print(f"🧪 Probando configuración: {config['name']}")
        print("-" * 30)
        
        if test_connection(
            config["host"],
            config["port"],
            config["database"],
            config["user"],
            config["password"]
        ):
            print(f"✅ ¡Configuración {config['name']} funciona!")
            print(f"   Usa esta configuración en docker-compose.yml:")
            print(f"   DB_HOST={config['host']}")
            success = True
            break
        else:
            print(f"❌ Configuración {config['name']} falló")
        
        print()
    
    if not success:
        print("❌ Ninguna configuración funcionó")
        print()
        print("🔧 Posibles soluciones:")
        print("1. Verificar que SQL Server esté ejecutándose")
        print("2. Verificar credenciales (usuario/contraseña)")
        print("3. Verificar que la base de datos exista")
        print("4. Verificar configuración de red/firewall")
        print("5. Verificar que SQL Server permita conexiones remotas")
    
    print()
    print("=" * 50)

if __name__ == "__main__":
    main()

