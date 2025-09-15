# 🐳 Dockerización del Proyecto Scraping

Este proyecto ha sido dockerizado para facilitar el despliegue y desarrollo.

## 📋 Requisitos

- Docker Desktop
- Docker Compose
- SQL Server ejecutándose en el host (DESKTOP-BO3S185)

## 🚀 Inicio Rápido

### 1. Construir y ejecutar
```bash
# Hacer ejecutable el script
chmod +x docker-build.sh

# Construir y ejecutar
./docker-build.sh
```

### 2. Acceder a la aplicación
- **Web**: http://localhost:5000

## 🔧 Comandos Útiles

### Construir imagen
```bash
docker-compose build
```

### Ejecutar servicios
```bash
docker-compose up -d
```

### Ver logs
```bash
# Todos los servicios
docker-compose logs -f

# Solo la aplicación web
docker-compose logs -f web

# Solo RabbitMQ
docker-compose logs -f rabbitmq
```

### Detener servicios
```bash
docker-compose down
```

### Detener y eliminar volúmenes
```bash
docker-compose down -v
```

## 🏗️ Estructura de Servicios

### Web (Puerto 5000)
- Aplicación Flask principal
- Conecta a SQL Server en el host
- Interfaz web para gestión
- **Nota**: RabbitMQ y el consumer están manejados por otros proyectos

## 🔧 Configuración

### Variables de Entorno
Las variables están definidas en `docker-compose.yml`:

```yaml
environment:
  - DB_HOST=host.docker.internal  # SQL Server en el host
  - DB_PORT=1433
  - DB_NAME=NeptunoMedicalAutomatico
  - DB_USER=sa
  - DB_PASSWORD=M@st3r2023
```

### Conexión a SQL Server
- **Host**: `host.docker.internal` (permite acceso al host desde Docker)
- **Puerto**: 1433
- **Base de datos**: NeptunoMedicalAutomatico
- **Usuario**: sa
- **Contraseña**: M@st3r2023

## 🐛 Solución de Problemas

### Error de conexión a SQL Server
```bash
# Verificar que SQL Server esté ejecutándose
sqlcmd -S DESKTOP-BO3S185 -U sa -P "M@st3r2023" -Q "SELECT @@VERSION"
```

### Error de permisos
```bash
# Hacer ejecutables los scripts
chmod +x docker-build.sh
chmod +x docker-entrypoint.sh
```

### Limpiar Docker
```bash
# Eliminar contenedores, redes e imágenes
docker-compose down --rmi all --volumes --remove-orphans

# Limpiar sistema Docker
docker system prune -a
```

## 📊 Monitoreo

### Estado de servicios
```bash
docker-compose ps
```

### Uso de recursos
```bash
docker stats
```

### Logs en tiempo real
```bash
docker-compose logs -f web
```

## 🔄 Desarrollo

### Modo desarrollo con recarga automática
```bash
# Montar código como volumen
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up
```

### Acceder al contenedor
```bash
docker-compose exec web bash
```

## 🚀 Producción

### Variables de entorno para producción
```bash
# Crear archivo .env.production
FLASK_ENV=production
DEBUG=False
SECRET_KEY=clave_secreta_fuerte_para_produccion
```

### Ejecutar en producción
```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```
