# -*- coding: utf-8 -*-
"""
Filtros personalizados para Jinja2
"""

def safe_unicode(value):
    """
    Filtro para manejar caracteres especiales y acentos de forma segura
    """
    if value is None:
        return ''
    
    if isinstance(value, str):
        # Intentar decodificar si está en bytes
        try:
            if isinstance(value, bytes):
                return value.decode('utf-8', errors='ignore')
            return value
        except (UnicodeDecodeError, UnicodeEncodeError):
            # Si hay error de codificación, intentar limpiar
            return value.encode('utf-8', errors='ignore').decode('utf-8')
    
    return str(value)

def register_filters(app):
    """Registrar filtros personalizados en la aplicación Flask"""
    app.jinja_env.filters['safe_unicode'] = safe_unicode
