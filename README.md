# 🤖 Sistema de Automatización Web

Sistema administrativo para automatizaciones web dinámicas desarrollado con Flask, SQL Server, Tailwind CSS y preparado para integración con Playwright.

## 🚀 Características

- **Gestión de URLs de automatización** con configuración completa
- **Campos de login dinámicos** con selectores CSS personalizables
- **Acciones post-login** (click, fill, upload) configurables
- **Interfaz moderna y responsive** con Tailwind CSS
- **Base de datos SQL Server** con SQLAlchemy ORM
- **Preparado para Playwright** con módulo de servicios listo
- **Variables de entorno** para configuración segura

## 📋 Requisitos Previos

- Python 3.8+
- SQL Server 2016+ o SQL Server Express
- ODBC Driver 17 for SQL Server
- pip (gestor de paquetes de Python)
- Usuario de Windows con permisos en SQL Server
- Base de datos `NeptunoMedicalAutomatico` creada en SQL Server

## 🛠️ Instalación

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd scraping
```

### 2. Crear entorno virtual
```bash
python -m venv venv

# En Windows
venv\Scripts\activate

# En macOS/Linux
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos SQL Server

Crear la base de datos en SQL Server:
```sql
CREATE DATABASE NeptunoMedicalAutomatico;
GO
```

### 5. Configurar variables de entorno

Copiar el archivo de ejemplo y editar con tus credenciales reales:
```bash
cp env.example .env
```

**⚠️ IMPORTANTE:** Editar el archivo `.env` con la configuración de SQL Server:
```env
# Configuración de Base de Datos SQL Server
# Usando autenticación Windows (Trusted_Connection)
DB_HOST=localhost
DB_PORT=1433
DB_NAME=NeptunoMedicalAutomatico

# Configuración de Flask
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=tu_clave_secreta_aqui_cambiala_en_produccion

# Configuración de la aplicación
DEBUG=True

# Configuración de Flask
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=tu_clave_secreta_aqui_cambiala_en_produccion

# Configuración de la aplicación
DEBUG=True
```

### 6. Crear las tablas en SQL Server

Ejecutar el script SQL para crear las tablas:
```sql
-- Ejecutar en SQL Server Management Studio o sqlcmd
-- El script ya está configurado para usar NeptunoMedicalAutomatico
USE [NeptunoMedicalAutomatico]
GO

-- Ejecutar el contenido del archivo create_tables_sqlserver.sql
```

### 7. Inicializar la base de datos
```bash
python run.py
```

## 🚀 Ejecución

### Desarrollo
```bash
python run.py
```

La aplicación estará disponible en: `http://localhost:5000`

### Producción
```bash
export FLASK_ENV=production
python app.py
```

## 📊 Estructura del Proyecto

```
scraping/
├── app/                  # Paquete principal de la aplicación
│   ├── __init__.py       # Inicialización de Flask
│   ├── models.py         # Modelos SQLAlchemy
│   ├── routes.py         # Rutas Flask (panel administrativo)
│   ├── services.py       # Placeholder para integración Playwright
│   └── templates/        # Plantillas HTML
│       ├── base.html     # Plantilla base
│       ├── index.html    # Página principal
│       ├── crear_url.html # Crear automatización
│       ├── ver_url.html  # Ver detalles
│       ├── agregar_campo_login.html
│       ├── agregar_accion.html
│       ├── sucursales.html # Lista de sucursales
│       ├── crear_sucursal.html # Crear sucursal
│       ├── editar_sucursal.html # Editar sucursal
│       ├── clientes_pacientes.html # Lista de clientes pacientes
│       ├── crear_cliente_paciente.html # Crear cliente paciente
│       └── editar_cliente_paciente.html # Editar cliente paciente
├── config.py             # Configuración de la aplicación
├── run.py                # Punto de entrada de la aplicación
├── requirements.txt      # Dependencias de Python
├── .env                  # Variables de entorno (DB credentials)
├── env.example           # Ejemplo de variables de entorno
└── README.md            # Este archivo
```

## 🗄️ Modelos de Base de Datos

### URLs de Automatización
```sql
CREATE TABLE urls_automatizacion (
    id UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    nombre NVARCHAR(255) NOT NULL,
    url_login NVARCHAR(255) NOT NULL,
    url_destino NVARCHAR(255),
    descripcion NTEXT,
    fecha_creacion DATETIME DEFAULT GETDATE()
);
```

### Campos de Login
```sql
CREATE TABLE campos_login (
    id UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    id_url UNIQUEIDENTIFIER NOT NULL REFERENCES urls_automatizacion(id) ON DELETE CASCADE,
    selector_html NVARCHAR(255) NOT NULL,
    valor_dinamico NVARCHAR(255)
);
```

### Acciones Post-Login
```sql
CREATE TABLE acciones_post_login (
    id UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    id_url UNIQUEIDENTIFIER NOT NULL REFERENCES urls_automatizacion(id) ON DELETE CASCADE,
    tipo_accion NVARCHAR(50) NOT NULL, -- fill, click, upload
    selector_html NVARCHAR(255) NOT NULL,
    valor_dinamico NVARCHAR(255)
);
```

### Sucursales
```sql
CREATE TABLE Sucursal (
    IdSucursal UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID() PRIMARY KEY,
    Codigo     VARCHAR(10) NOT NULL UNIQUE,
    Nombre     VARCHAR(100) NOT NULL,
    Direccion  VARCHAR(200) NULL,
    Activo     BIT NOT NULL DEFAULT 1,
    FechaCreacion DATETIME NOT NULL DEFAULT GETDATE()
);
```

### Clientes Pacientes
```sql
CREATE TABLE ClientePaciente (
    IdClientePaciente UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID() PRIMARY KEY,
    CedulaCliente   VARCHAR(20) NOT NULL,
    CedulaPaciente  VARCHAR(20) NOT NULL,
    NumeroPersona   VARCHAR(50) NOT NULL,
    Relacion        VARCHAR(50) NULL,
    Region          VARCHAR(50) NULL,
    Producto        VARCHAR(50) NULL,
    NumeroContrato  VARCHAR(50) NULL,
    CodigoPlan      VARCHAR(50) NULL,
    Nivel           VARCHAR(50) NULL,
    Activo          BIT NOT NULL DEFAULT 1,
    FechaCreacion   DATETIME NOT NULL DEFAULT GETDATE()
);
```

## 🎯 Uso del Sistema

### 1. Crear una Automatización
1. Ve a la página principal
2. Haz clic en "Nueva Automatización"
3. Completa los campos:
   - **Nombre**: Identificador descriptivo
   - **URL Login**: Página donde hacer login
   - **URL Destino**: Página a la que navegar después (opcional)
   - **Descripción**: Información adicional

### 2. Agregar Campos de Login
1. Ve a los detalles de la automatización
2. Haz clic en "Agregar Campo"
3. Configura:
   - **Selector CSS**: Identificador del campo (ej: `#username`)
   - **Valor**: Texto a escribir en el campo

### 3. Agregar Acciones Post-Login
1. Ve a los detalles de la automatización
2. Haz clic en "Agregar Acción"
3. Configura:
   - **Tipo**: Click, Fill o Upload
   - **Selector CSS**: Identificador del elemento
   - **Valor**: Texto para Fill o ruta para Upload

### 4. Ejecutar Automatización
1. Ve a los detalles de la automatización
2. Haz clic en "Ejecutar"
3. El sistema ejecutará la automatización con Playwright

## 🏢 Gestión de Sucursales

### 1. Ver Sucursales
1. Ve a la página principal
2. Haz clic en "Sucursales" en el menú de navegación
3. Verás la lista de todas las sucursales con opciones de búsqueda y filtrado

### 2. Crear Nueva Sucursal
1. Ve a la página de sucursales
2. Haz clic en "Nueva Sucursal"
3. Completa los campos:
   - **Código**: Identificador único (máximo 10 caracteres)
   - **Nombre**: Nombre descriptivo de la sucursal
   - **Dirección**: Ubicación física (opcional)
   - **Estado**: Activa o Inactiva

### 3. Editar Sucursal
1. Ve a la página de sucursales
2. Haz clic en el icono de editar (lápiz) junto a la sucursal
3. Modifica los campos necesarios
4. Guarda los cambios

### 4. Eliminar Sucursal
1. Ve a la página de sucursales
2. Haz clic en el icono de eliminar (basura) junto a la sucursal
3. Confirma la eliminación en el modal

### 5. API de Sucursales
El sistema incluye endpoints API para integración:
- `GET /api/sucursales` - Obtener todas las sucursales activas
- `GET /api/sucursal/<id>` - Obtener una sucursal específica

## 🏥 Gestión de Clientes Pacientes

### 1. Ver Clientes Pacientes
1. Ve a la página principal
2. Haz clic en "Clientes Pacientes" en el menú de navegación
3. Verás la lista de todos los clientes pacientes con opciones de búsqueda y filtrado

### 2. Crear Nuevo Cliente Paciente
1. Ve a la página de clientes pacientes
2. Haz clic en "Nuevo Cliente Paciente"
3. Completa los campos obligatorios:
   - **Cédula Cliente**: Identificación del cliente (máximo 20 caracteres)
   - **Cédula Paciente**: Identificación del paciente (máximo 20 caracteres)
   - **Número de Persona**: Identificador único de la persona (máximo 50 caracteres)
4. Completa los campos opcionales:
   - **Relación**: Tipo de relación entre cliente y paciente
   - **Región**: Región geográfica
   - **Producto**: Tipo de producto contratado
   - **Número de Contrato**: Identificador del contrato
   - **Código de Plan**: Código del plan de salud
   - **Nivel**: Nivel del plan
   - **Estado**: Activo o Inactivo

### 3. Editar Cliente Paciente
1. Ve a la página de clientes pacientes
2. Haz clic en el icono de editar (lápiz) junto al cliente paciente
3. Modifica los campos necesarios
4. Guarda los cambios

### 4. Eliminar Cliente Paciente
1. Ve a la página de clientes pacientes
2. Haz clic en el icono de eliminar (basura) junto al cliente paciente
3. Confirma la eliminación en el modal

### 5. API de Clientes Pacientes
El sistema incluye endpoints API para integración:
- `GET /api/clientes_pacientes` - Obtener todos los clientes pacientes activos
- `GET /api/cliente_paciente/<id>` - Obtener un cliente paciente específico

## 🔧 Configuración de Playwright

Para usar las automatizaciones con Playwright:

### Instalar Playwright
```bash
pip install playwright
playwright install
```

### Integración con el Sistema
El módulo `services.py` está preparado para integrarse con el sistema. Para activar las automatizaciones:

1. Importa el módulo en `app.py`
2. Usa `AutomatizacionService` para ejecutar automatizaciones
3. Configura las credenciales necesarias

## 🎨 Personalización

### Estilos CSS
Los estilos están basados en Tailwind CSS desde CDN. Para personalizar:

1. Edita `templates/base.html`
2. Modifica las clases de Tailwind
3. Agrega estilos personalizados en la sección `<style>`

### Funcionalidad
Para agregar nuevas funcionalidades:

1. Agrega rutas en `app.py`
2. Crea plantillas HTML en `templates/`
3. Actualiza los modelos de base de datos si es necesario

## 🔄 Migración de PostgreSQL a SQL Server

Si estás migrando desde PostgreSQL, sigue estos pasos:

### 1. Preparar SQL Server
- Instalar SQL Server 2016+ o SQL Server Express
- Instalar ODBC Driver 17 for SQL Server
- Crear la base de datos de destino

### 2. Crear Tablas
Ejecutar el script `create_tables_sqlserver.sql` en tu base de datos SQL Server.

### 3. Migrar Datos
```bash
# Instalar dependencias adicionales para migración
pip install psycopg2-binary

# Ejecutar script de migración
python migrate_to_sqlserver.py
```

### 4. Verificar Migración
- Revisar que todos los datos se hayan migrado correctamente
- Verificar las relaciones entre tablas
- Probar la aplicación con la nueva base de datos

### 5. Limpiar
```bash
# Desinstalar psycopg2-binary (ya no necesario)
pip uninstall psycopg2-binary

# Verificar que la aplicación funcione con SQL Server
python run.py
```

## 🔒 Seguridad

### Variables de Entorno
- Nunca commits credenciales reales
- Usa `.env` para configuración local
- En producción, usa variables de entorno del sistema

### Base de Datos
- Usa contraseñas fuertes para SQL Server
- Configura firewall para la base de datos
- Haz backups regulares

## 🐛 Solución de Problemas

### Error de Conexión a SQL Server
```bash
# Verificar que SQL Server esté ejecutándose
# En Windows: Servicios > SQL Server (MSSQLSERVER)
# En Linux: sudo systemctl status mssql-server

# Verificar credenciales en .env
# Probar conexión manual con sqlcmd
sqlcmd -S localhost,1433 -U tu_usuario -P tu_contraseña -d tu_base_de_datos
```

### Error de Dependencias
```bash
# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall

# Verificar versión de Python
python --version
```

### Error de Playwright
```bash
# Reinstalar navegadores de Playwright
playwright install

# Verificar instalación
python -c "from playwright.async_api import async_playwright; print('Playwright OK')"
```

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

## 🤝 Contribuciones

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📞 Soporte

Para soporte técnico o preguntas:
- Abre un issue en el repositorio
- Contacta al equipo de desarrollo

---

**Desarrollado con ❤️ usando Flask, SQL Server, Tailwind CSS y Playwright** 