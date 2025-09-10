#!/usr/bin/env python3
"""
Script de migración de PostgreSQL a SQL Server
Ejecutar después de crear las tablas en SQL Server
"""

import os
import psycopg2
import pyodbc
from dotenv import load_dotenv
import logging
import uuid

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Cargar variables de entorno
load_dotenv('.env')

def get_postgres_connection():
    """Conectar a PostgreSQL"""
    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT'),
            database=os.getenv('DB_NAME'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD')
        )
        logger.info("Conexión a PostgreSQL establecida")
        return conn
    except Exception as e:
        logger.error(f"Error conectando a PostgreSQL: {e}")
        return None

def get_sqlserver_connection():
    """Conectar a SQL Server usando autenticación Windows"""
    try:
        # Usar variables de entorno para SQL Server con autenticación Windows
        conn_str = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={os.getenv('DB_HOST')},{os.getenv('DB_PORT')};"
            f"DATABASE={os.getenv('DB_NAME')};"
            f"Trusted_Connection=yes;"
        )
        conn = pyodbc.connect(conn_str)
        logger.info("Conexión a SQL Server establecida usando autenticación Windows")
        return conn
    except Exception as e:
        logger.error(f"Error conectando a SQL Server: {e}")
        return None

def convert_id_to_guid(id_value):
    """Convertir ID de PostgreSQL a GUID para SQL Server"""
    if id_value is None:
        return str(uuid.uuid4())
    
    # Si ya es un string que parece GUID, devolverlo tal como está
    if isinstance(id_value, str) and len(id_value) == 36 and '-' in id_value:
        return id_value
    
    # Si es un entero o string numérico, generar un nuevo GUID
    return str(uuid.uuid4())

def migrate_table(pg_conn, sql_conn, table_name, columns, id_mapping=None):
    """Migrar una tabla específica"""
    try:
        # Obtener datos de PostgreSQL
        pg_cursor = pg_conn.cursor()
        pg_cursor.execute(f"SELECT {', '.join(columns)} FROM {table_name}")
        rows = pg_cursor.fetchall()
        
        if not rows:
            logger.info(f"Tabla {table_name} está vacía, saltando...")
            return
        
        # Insertar en SQL Server
        sql_cursor = sql_conn.cursor()
        placeholders = ', '.join(['?' for _ in columns])
        insert_query = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})"
        
        for row in rows:
            # Convertir IDs si es necesario
            converted_row = list(row)
            if id_mapping:
                for col_idx, conversion_func in id_mapping.items():
                    if col_idx < len(converted_row):
                        converted_row[col_idx] = conversion_func(converted_row[col_idx])
            
            sql_cursor.execute(insert_query, converted_row)
        
        sql_conn.commit()
        logger.info(f"Migrados {len(rows)} registros de {table_name}")
        
    except Exception as e:
        logger.error(f"Error migrando tabla {table_name}: {e}")
        sql_conn.rollback()

def main():
    """Función principal de migración"""
    logger.info("Iniciando migración de PostgreSQL a SQL Server...")
    logger.info(f"Base de datos destino: {os.getenv('DB_NAME')}")
    
    # Conectar a ambas bases de datos
    pg_conn = get_postgres_connection()
    sql_conn = get_sqlserver_connection()
    
    if not pg_conn or not sql_conn:
        logger.error("No se pudo conectar a una o ambas bases de datos")
        return
    
    try:
        # Definir tablas y columnas a migrar con mapeo de IDs
        tables_to_migrate = [
            {
                'name': 'urls_automatizacion',
                'columns': ['id', 'nombre', 'url_login', 'url_destino', 'descripcion', 'fecha_creacion'],
                'id_mapping': {0: convert_id_to_guid}  # Columna id (índice 0)
            },
            {
                'name': 'campos_login',
                'columns': ['id', 'id_url', 'selector_html', 'valor_dinamico'],
                'id_mapping': {0: convert_id_to_guid, 1: convert_id_to_guid}  # id e id_url
            },
            {
                'name': 'acciones_post_login',
                'columns': ['id', 'id_url', 'tipo_accion', 'selector_html', 'valor_dinamico'],
                'id_mapping': {0: convert_id_to_guid, 1: convert_id_to_guid}  # id e id_url
            },
            {
                'name': 'columnas_disponibles',
                'columns': ['id_columna', 'nombre_columna_bd', 'descripcion', 'tipo_dato'],
                'id_mapping': {0: convert_id_to_guid}  # id_columna
            },
            {
                'name': 'reporte_cabecera',
                'columns': ['id_reporte', 'nombre_reporte', 'descripcion', 'fecha_creacion'],
                'id_mapping': {0: convert_id_to_guid}  # id_reporte
            },
            {
                'name': 'reporte_columnas_detalle',
                'columns': ['id_detalle', 'id_reporte', 'nombre_columna_bd', 'nombre_excel', 'orden', 'filtro', 'color'],
                'id_mapping': {0: convert_id_to_guid, 1: convert_id_to_guid}  # id_detalle e id_reporte
            }
        ]
        
        # Migrar cada tabla
        for table in tables_to_migrate:
            logger.info(f"Migrando tabla: {table['name']}")
            migrate_table(pg_conn, sql_conn, table['name'], table['columns'], table.get('id_mapping'))
        
        logger.info("Migración completada exitosamente!")
        
    except Exception as e:
        logger.error(f"Error durante la migración: {e}")
    finally:
        # Cerrar conexiones
        if pg_conn:
            pg_conn.close()
        if sql_conn:
            sql_conn.close()
        logger.info("Conexiones cerradas")

if __name__ == "__main__":
    main()
