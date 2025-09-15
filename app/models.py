# SQLAlchemy models
from app import db
from datetime import datetime
import uuid

class URLAutomatizacion(db.Model):
    __tablename__ = 'urls_automatizacion'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre = db.Column(db.String(255), nullable=False)
    url_login = db.Column(db.String(1000), nullable=False)
    url_destino = db.Column(db.String(1000))
    descripcion = db.Column(db.Text)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow, nullable=True)
    
    # Relaciones
    campos_login = db.relationship('CampoLogin', backref='url_automatizacion', cascade='all, delete-orphan')
    acciones_post_login = db.relationship('AccionPostLogin', backref='url_automatizacion', cascade='all, delete-orphan')

class CampoLogin(db.Model):
    __tablename__ = 'campos_login'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    id_url = db.Column(db.String(36), db.ForeignKey('urls_automatizacion.id'), nullable=False)
    selector_html = db.Column(db.String(255), nullable=False)
    valor_dinamico = db.Column(db.String(255))

class AccionPostLogin(db.Model):
    __tablename__ = 'acciones_post_login'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    id_url = db.Column(db.String(36), db.ForeignKey('urls_automatizacion.id'), nullable=False)
    tipo_accion = db.Column(db.String(50), nullable=False)  # fill, click, upload
    selector_html = db.Column(db.String(255), nullable=False)
    valor_dinamico = db.Column(db.String(255))

class ColumnaDisponible(db.Model):
    __tablename__ = 'columnas_disponibles'
    
    id_columna = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre_columna_bd = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)
    tipo_dato = db.Column(db.String(50), nullable=False)
    
    # Tipos de datos permitidos en SQL Server
    TIPOS_DATOS_PERMITIDOS = [
        'varchar', 'nvarchar', 'char', 'nchar',
        'int', 'bigint', 'smallint', 'tinyint',
        'decimal', 'numeric', 'float', 'real',
        'date', 'datetime', 'datetime2', 'smalldatetime',
        'bit', 'text', 'ntext', 'image',
        'binary', 'varbinary', 'uniqueidentifier',
        'money', 'smallmoney'
    ]
    
    def __init__(self, **kwargs):
        # Validar tipo de dato antes de crear
        if 'tipo_dato' in kwargs:
            tipo = kwargs['tipo_dato'].lower()
            if tipo not in self.TIPOS_DATOS_PERMITIDOS:
                raise ValueError(f"Tipo de dato '{tipo}' no está permitido. Tipos permitidos: {', '.join(self.TIPOS_DATOS_PERMITIDOS)}")
        super().__init__(**kwargs)

class ReporteCabecera(db.Model):
    __tablename__ = 'reporte_cabecera'
    
    id_reporte = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre_reporte = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relación con detalles
    columnas_detalle = db.relationship('ReporteColumnasDetalle', backref='reporte_cabecera', cascade='all, delete-orphan')

class ReporteColumnasDetalle(db.Model):
    __tablename__ = 'reporte_columnas_detalle'
    
    id_detalle = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    id_reporte = db.Column(db.String(36), db.ForeignKey('reporte_cabecera.id_reporte'), nullable=False)
    nombre_columna_bd = db.Column(db.String(100), nullable=False)
    nombre_excel = db.Column(db.String(100), nullable=False)
    orden = db.Column(db.Integer, nullable=False)
    filtro = db.Column(db.String(2), nullable=False, default='NO')
    color = db.Column(db.String(7), nullable=True)  # Código hexadecimal
    
    # Validaciones
    __table_args__ = (
        db.CheckConstraint("filtro IN ('SI', 'NO')", name='check_filtro_values'),
    )
    
    def __init__(self, **kwargs):
        # Validar filtro
        if 'filtro' in kwargs:
            filtro = kwargs['filtro'].upper()
            if filtro not in ['SI', 'NO']:
                raise ValueError("El filtro solo puede ser 'SI' o 'NO'")
            kwargs['filtro'] = filtro
        
        # Validar color (código hexadecimal)
        if 'color' in kwargs and kwargs['color']:
            color = kwargs['color'].upper()
            if not color.startswith('#') or len(color) != 7:
                raise ValueError("El color debe ser un código hexadecimal válido (ej: #FF0000)")
            kwargs['color'] = color
        
        super().__init__(**kwargs)

class Sucursal(db.Model):
    __tablename__ = 'Sucursal'
    
    IdSucursal = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    Codigo = db.Column(db.String(10), nullable=False, unique=True)
    Nombre = db.Column(db.String(100), nullable=False)
    Direccion = db.Column(db.String(200), nullable=True)
    Activo = db.Column(db.Boolean, nullable=False, default=True)
    FechaCreacion = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def __init__(self, **kwargs):
        # Validar código único
        if 'Codigo' in kwargs:
            codigo = kwargs['Codigo'].strip().upper()
            if len(codigo) > 10:
                raise ValueError("El código no puede tener más de 10 caracteres")
            kwargs['Codigo'] = codigo
        
        # Validar nombre
        if 'Nombre' in kwargs:
            nombre = kwargs['Nombre'].strip()
            if len(nombre) > 100:
                raise ValueError("El nombre no puede tener más de 100 caracteres")
            kwargs['Nombre'] = nombre
        
        # Validar dirección
        if 'Direccion' in kwargs and kwargs['Direccion']:
            direccion = kwargs['Direccion'].strip()
            if len(direccion) > 200:
                raise ValueError("La dirección no puede tener más de 200 caracteres")
            kwargs['Direccion'] = direccion
        
        super().__init__(**kwargs)
    
    def to_dict(self):
        """Convertir el modelo a diccionario para JSON"""
        return {
            'IdSucursal': self.IdSucursal,
            'Codigo': self.Codigo,
            'Nombre': self.Nombre,
            'Direccion': self.Direccion,
            'Activo': self.Activo,
            'FechaCreacion': self.FechaCreacion.isoformat() if self.FechaCreacion else None
        } 

class ClientePaciente(db.Model):
    __tablename__ = 'ClientePaciente'
    
    IdClientePaciente = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    CedulaCliente = db.Column(db.String(20), nullable=False)
    CedulaPaciente = db.Column(db.String(20), nullable=False)
    NumeroPersona = db.Column(db.String(50), nullable=False)
    Relacion = db.Column(db.String(50), nullable=True)
    Region = db.Column(db.String(50), nullable=True)
    Producto = db.Column(db.String(50), nullable=True)
    NumeroContrato = db.Column(db.String(50), nullable=True)
    CodigoPlan = db.Column(db.String(50), nullable=True)
    Nivel = db.Column(db.String(50), nullable=True)
    Activo = db.Column(db.Boolean, nullable=False, default=True)
    FechaCreacion = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def __init__(self, **kwargs):
        # Validar cédula cliente
        if 'CedulaCliente' in kwargs:
            cedula_cliente = kwargs['CedulaCliente'].strip()
            if len(cedula_cliente) > 20:
                raise ValueError("La cédula del cliente no puede tener más de 20 caracteres")
            kwargs['CedulaCliente'] = cedula_cliente
        
        # Validar cédula paciente
        if 'CedulaPaciente' in kwargs:
            cedula_paciente = kwargs['CedulaPaciente'].strip()
            if len(cedula_paciente) > 20:
                raise ValueError("La cédula del paciente no puede tener más de 20 caracteres")
            kwargs['CedulaPaciente'] = cedula_paciente
        
        # Validar número de persona
        if 'NumeroPersona' in kwargs:
            numero_persona = kwargs['NumeroPersona'].strip()
            if len(numero_persona) > 50:
                raise ValueError("El número de persona no puede tener más de 50 caracteres")
            kwargs['NumeroPersona'] = numero_persona
        
        # Validar relación
        if 'Relacion' in kwargs and kwargs['Relacion']:
            relacion = kwargs['Relacion'].strip()
            if len(relacion) > 50:
                raise ValueError("La relación no puede tener más de 50 caracteres")
            kwargs['Relacion'] = relacion
        
        # Validar región
        if 'Region' in kwargs and kwargs['Region']:
            region = kwargs['Region'].strip()
            if len(region) > 50:
                raise ValueError("La región no puede tener más de 50 caracteres")
            kwargs['Region'] = region
        
        # Validar producto
        if 'Producto' in kwargs and kwargs['Producto']:
            producto = kwargs['Producto'].strip()
            if len(producto) > 50:
                raise ValueError("El producto no puede tener más de 50 caracteres")
            kwargs['Producto'] = producto
        
        # Validar número de contrato
        if 'NumeroContrato' in kwargs and kwargs['NumeroContrato']:
            numero_contrato = kwargs['NumeroContrato'].strip()
            if len(numero_contrato) > 50:
                raise ValueError("El número de contrato no puede tener más de 50 caracteres")
            kwargs['NumeroContrato'] = numero_contrato
        
        # Validar código de plan
        if 'CodigoPlan' in kwargs and kwargs['CodigoPlan']:
            codigo_plan = kwargs['CodigoPlan'].strip()
            if len(codigo_plan) > 50:
                raise ValueError("El código de plan no puede tener más de 50 caracteres")
            kwargs['CodigoPlan'] = codigo_plan
        
        # Validar nivel
        if 'Nivel' in kwargs and kwargs['Nivel']:
            nivel = kwargs['Nivel'].strip()
            if len(nivel) > 50:
                raise ValueError("El nivel no puede tener más de 50 caracteres")
            kwargs['Nivel'] = nivel
        
        super().__init__(**kwargs)
    
    def to_dict(self):
        """Convertir el modelo a diccionario para JSON"""
        def safe_encode(value):
            """Codificar de forma segura los valores para evitar problemas de encoding"""
            if value is None:
                return None
            if isinstance(value, str):
                # Asegurar que el string esté en UTF-8
                return value.encode('utf-8', errors='ignore').decode('utf-8')
            return value
        
        return {
            'IdClientePaciente': self.IdClientePaciente,
            'CedulaCliente': safe_encode(self.CedulaCliente),
            'CedulaPaciente': safe_encode(self.CedulaPaciente),
            'NumeroPersona': safe_encode(self.NumeroPersona),
            'Relacion': safe_encode(self.Relacion),
            'Region': safe_encode(self.Region),
            'Producto': safe_encode(self.Producto),
            'NumeroContrato': safe_encode(self.NumeroContrato),
            'CodigoPlan': safe_encode(self.CodigoPlan),
            'Nivel': safe_encode(self.Nivel),
            'Activo': self.Activo,
            'FechaCreacion': self.FechaCreacion.isoformat() if self.FechaCreacion else None
                 } 

class ConsultaPoliza(db.Model):
    __tablename__ = 'consulta_poliza'
    
    IdConsulta = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    NombreAseguradora = db.Column(db.String(200), nullable=False)
    CedulaCliente = db.Column(db.String(20), nullable=False)
    NombreCliente = db.Column(db.String(200), nullable=False)
    Estado = db.Column(db.String(50), nullable=False, default='PENDIENTE')  # PENDIENTE, PROCESANDO, COMPLETADO, ERROR
    Resultado = db.Column(db.Text, nullable=True)
    FechaCreacion = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    FechaProcesamiento = db.Column(db.DateTime, nullable=True)
    Error = db.Column(db.Text, nullable=True)
    
    def __init__(self, **kwargs):
        # Validar nombre de aseguradora
        if 'NombreAseguradora' in kwargs:
            aseguradora = kwargs['NombreAseguradora'].strip()
            if len(aseguradora) > 200:
                raise ValueError("El nombre de la aseguradora no puede tener más de 200 caracteres")
            kwargs['NombreAseguradora'] = aseguradora
        
        # Validar cédula
        if 'CedulaCliente' in kwargs:
            cedula = kwargs['CedulaCliente'].strip()
            if len(cedula) > 20:
                raise ValueError("La cédula no puede tener más de 20 caracteres")
            kwargs['CedulaCliente'] = cedula
        
        # Validar nombre del cliente
        if 'NombreCliente' in kwargs:
            nombre = kwargs['NombreCliente'].strip()
            if len(nombre) > 200:
                raise ValueError("El nombre del cliente no puede tener más de 200 caracteres")
            kwargs['NombreCliente'] = nombre
        
        super().__init__(**kwargs)
    
    def to_dict(self):
        """Convertir el modelo a diccionario para JSON"""
        return {
            'IdConsulta': self.IdConsulta,
            'NombreAseguradora': self.NombreAseguradora,
            'CedulaCliente': self.CedulaCliente,
            'NombreCliente': self.NombreCliente,
            'Estado': self.Estado,
            'Resultado': self.Resultado,
            'FechaCreacion': self.FechaCreacion.isoformat() if self.FechaCreacion else None,
            'FechaProcesamiento': self.FechaProcesamiento.isoformat() if self.FechaProcesamiento else None,
            'Error': self.Error
        }

class InformacionCapturada(db.Model):
    __tablename__ = 'informacion_capturada'
    
    IdInformacion = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    IdUrl = db.Column(db.String(36), db.ForeignKey('urls_automatizacion.id'), nullable=False)
    NombreCampo = db.Column(db.String(100), nullable=False)
    ValorCampo = db.Column(db.Text, nullable=True)
    TipoCampo = db.Column(db.String(50), nullable=False)  # text, select, checkbox, radio, etc.
    SelectorCSS = db.Column(db.String(500), nullable=False)
    BotonEnvio = db.Column(db.String(500), nullable=False, default='button[type="submit"]') # Selector CSS del botón de envío
    Orden = db.Column(db.Integer, nullable=False, default=1)
    Obligatorio = db.Column(db.Boolean, nullable=False, default=False)
    Activo = db.Column(db.Boolean, nullable=False, default=True)
    FechaCreacion = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relación con URL
    url_automatizacion = db.relationship('URLAutomatizacion', backref='informacion_capturada')
    
    def __init__(self, **kwargs):
        # Validar nombre del campo
        if 'NombreCampo' in kwargs:
            nombre = kwargs['NombreCampo'].strip()
            if len(nombre) > 100:
                raise ValueError("El nombre del campo no puede tener más de 100 caracteres")
            kwargs['NombreCampo'] = nombre
        
        # Validar selector CSS
        if 'SelectorCSS' in kwargs:
            selector = kwargs['SelectorCSS'].strip()
            if len(selector) > 500:
                raise ValueError("El selector CSS no puede tener más de 500 caracteres")
            kwargs['SelectorCSS'] = selector
        
        # Validar botón de envío
        if 'BotonEnvio' in kwargs:
            boton = kwargs['BotonEnvio'].strip()
            if len(boton) > 500:
                raise ValueError("El selector del botón de envío no puede tener más de 500 caracteres")
            kwargs['BotonEnvio'] = boton
        
        # Validar tipo de campo
        tipos_permitidos = ['text', 'input', 'select', 'checkbox', 'radio', 'textarea', 'file', 'date', 'email', 'number']
        if 'TipoCampo' in kwargs:
            tipo = kwargs['TipoCampo'].lower()
            if tipo not in tipos_permitidos:
                raise ValueError(f"Tipo de campo '{tipo}' no está permitido. Tipos permitidos: {', '.join(tipos_permitidos)}")
            kwargs['TipoCampo'] = tipo
        
        # Establecer valores por defecto si no se proporcionan
        if 'BotonEnvio' not in kwargs or not kwargs['BotonEnvio']:
            kwargs['BotonEnvio'] = 'button[type="submit"]'
        
        if 'Orden' not in kwargs:
            kwargs['Orden'] = 1
            
        if 'Obligatorio' not in kwargs:
            kwargs['Obligatorio'] = False
            
        if 'Activo' not in kwargs:
            kwargs['Activo'] = True
        
        super().__init__(**kwargs)
    
    def to_dict(self):
        """Convertir el modelo a diccionario para JSON"""
        return {
            'IdInformacion': self.IdInformacion,
            'IdUrl': self.IdUrl,
            'NombreCampo': self.NombreCampo,
            'ValorCampo': self.ValorCampo,
            'TipoCampo': self.TipoCampo,
            'SelectorCSS': self.SelectorCSS,
            'BotonEnvio': self.BotonEnvio,
            'Orden': self.Orden,
            'Obligatorio': self.Obligatorio,
            'Activo': self.Activo,
            'FechaCreacion': self.FechaCreacion.isoformat() if self.FechaCreacion else None
        } 