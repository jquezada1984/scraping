# 🔄 Guía de Migración: PostgreSQL → SQL Server

Esta guía te ayudará a migrar tu aplicación de PostgreSQL a SQL Server paso a paso.

## 📋 Prerrequisitos

### En tu máquina de desarrollo:
- Python 3.8+
- pip (gestor de paquetes)
- Acceso a tu base de datos PostgreSQL actual
- Acceso a la base de datos SQL Server `NeptunoMedicalAutomatico`
- Usuario de Windows con permisos en SQL Server

### En SQL Server:
- SQL Server 2016+ o SQL Server Express
- ODBC Driver 17 for SQL Server
- Base de datos `NeptunoMedicalAutomatico` creada y accesible
- Autenticación Windows habilitada
- Usuario de Windows con permisos de lectura/escritura en la base de datos

## 🚀 Pasos de Migración

### Paso 1: Preparar el Entorno

1. **Hacer backup de tu base de datos PostgreSQL actual**
   ```bash
   pg_dump -h localhost -U tu_usuario -d tu_base_de_datos > backup_postgresql.sql
   ```

2. **Instalar dependencias adicionales para migración**
   ```bash
   pip install psycopg2-binary
   ```

3. **Verificar que puedas conectar a ambas bases de datos**

### Paso 2: Crear las Tablas en SQL Server

1. **Abrir SQL Server Management Studio (SSMS) o usar sqlcmd**

2. **Conectar a tu instancia de SQL Server usando autenticación Windows**

3. **Ejecutar el script `create_tables_sqlserver.sql`**
   - El script ya está configurado para usar `NeptunoMedicalAutomatico`
   - **Nota importante**: Las tablas usan `uniqueidentifier` con `DEFAULT NEWID()` para las claves primarias
   - Ejecutar todo el script

4. **Verificar que las tablas se hayan creado correctamente**
   ```sql
   USE [NeptunoMedicalAutomatico]
   GO
   
   SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES 
   WHERE TABLE_TYPE = 'BASE TABLE' AND TABLE_SCHEMA = 'dbo'
   ORDER BY TABLE_NAME
   ```

### Paso 3: Configurar Variables de Entorno

1. **Crear archivo `.env` para SQL Server**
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
   ```

2. **Verificar que puedas acceder a la base de datos con tu usuario de Windows**

### Paso 4: Migrar los Datos

1. **Ejecutar el script de migración**
   ```bash
   python migrate_to_sqlserver.py
   ```

2. **Revisar los logs para verificar que no haya errores**
   - **Nota**: El script convertirá automáticamente los IDs de PostgreSQL a GUIDs únicos para SQL Server

3. **Verificar que los datos se hayan migrado correctamente**
   ```sql
   USE [NeptunoMedicalAutomatico]
   GO
   
   -- Verificar conteo de registros
   SELECT 'urls_automatizacion' as tabla, COUNT(*) as registros FROM urls_automatizacion
   UNION ALL
   SELECT 'campos_login', COUNT(*) FROM campos_login
   UNION ALL
   SELECT 'acciones_post_login', COUNT(*) FROM acciones_post_login
   UNION ALL
   SELECT 'columnas_disponibles', COUNT(*) FROM columnas_disponibles
   UNION ALL
   SELECT 'reporte_cabecera', COUNT(*) FROM reporte_cabecera
   UNION ALL
   SELECT 'reporte_columnas_detalle', COUNT(*) FROM reporte_columnas_detalle
   ```

### Paso 5: Probar la Aplicación

1. **Verificar que la aplicación se conecte a SQL Server**
   ```bash
   python run.py
   ```

2. **Navegar por la aplicación y verificar que funcione correctamente**

3. **Probar las funcionalidades principales:**
   - Crear nueva automatización
   - Ver listado de automatizaciones
   - Agregar campos de login
   - Agregar acciones post-login

### Paso 6: Limpiar y Finalizar

1. **Desinstalar dependencias de PostgreSQL**
   ```bash
   pip uninstall psycopg2-binary
   ```

2. **Verificar que requirements.txt esté actualizado**
   ```bash
   pip freeze > requirements.txt
   ```

3. **Hacer commit de los cambios**
   ```bash
   git add .
   git commit -m "Migración completada: PostgreSQL → SQL Server (NeptunoMedicalAutomatico) con uniqueidentifier"
   ```

## 🔍 Verificación de la Migración

### Verificar Estructura de Tablas
```sql
USE [NeptunoMedicalAutomatico]
GO

-- Verificar que todas las tablas existan
SELECT TABLE_NAME, TABLE_TYPE 
FROM INFORMATION_SCHEMA.TABLES 
WHERE TABLE_SCHEMA = 'dbo' AND TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_NAME
```

### Verificar Tipos de Datos de Claves Primarias
```sql
USE [NeptunoMedicalAutomatico]
GO

-- Verificar que las claves primarias sean uniqueidentifier
SELECT 
    c.TABLE_NAME,
    c.COLUMN_NAME,
    c.DATA_TYPE,
    c.COLUMN_DEFAULT
FROM INFORMATION_SCHEMA.COLUMNS c
INNER JOIN INFORMATION_SCHEMA.KEY_COLUMN_USAGE kcu 
    ON c.TABLE_NAME = kcu.TABLE_NAME 
    AND c.COLUMN_NAME = kcu.COLUMN_NAME
INNER JOIN INFORMATION_SCHEMA.TABLE_CONSTRAINTS tc 
    ON kcu.TABLE_NAME = tc.TABLE_NAME 
    AND kcu.CONSTRAINT_NAME = tc.CONSTRAINT_NAME
WHERE tc.CONSTRAINT_TYPE = 'PRIMARY KEY'
ORDER BY c.TABLE_NAME, c.COLUMN_NAME
```

### Verificar Relaciones
```sql
USE [NeptunoMedicalAutomatico]
GO

-- Verificar claves foráneas
SELECT 
    fk.name AS FK_name,
    OBJECT_NAME(fk.parent_object_id) AS Table_name,
    COL_NAME(fkc.parent_object_id, fkc.parent_column_id) AS Column_name,
    OBJECT_NAME(fk.referenced_object_id) AS Referenced_table_name,
    COL_NAME(fkc.referenced_object_id, fkc.referenced_column_id) AS Referenced_column_name
FROM sys.foreign_keys AS fk
INNER JOIN sys.foreign_key_columns AS fkc ON fk.object_id = fkc.constraint_object_id
ORDER BY Table_name, FK_name
```

### Verificar Datos
```sql
USE [NeptunoMedicalAutomatico]
GO

-- Verificar que no haya tablas vacías (si tenías datos)
SELECT 
    'urls_automatizacion' as tabla, COUNT(*) as registros 
FROM urls_automatizacion
WHERE COUNT(*) = 0
```

## 🔐 Configuración de Permisos en SQL Server

Para que la autenticación Windows funcione correctamente:

1. **Verificar que tu usuario de Windows esté en SQL Server**
   ```sql
   SELECT name, type_desc FROM sys.server_principals 
   WHERE name = 'DOMINIO\TuUsuario' OR name = 'NT AUTHORITY\SYSTEM'
   ```

2. **Crear login para tu usuario de Windows si no existe**
   ```sql
   CREATE LOGIN [DOMINIO\TuUsuario] FROM WINDOWS
   GO
   ```

3. **Asignar permisos en la base de datos**
   ```sql
   USE [NeptunoMedicalAutomatico]
   GO
   
   CREATE USER [DOMINIO\TuUsuario] FOR LOGIN [DOMINIO\TuUsuario]
   GO
   
   ALTER ROLE db_datareader ADD MEMBER [DOMINIO\TuUsuario]
   ALTER ROLE db_datawriter ADD MEMBER [DOMINIO\TuUsuario]
   GO
   ```

## 🚨 Solución de Problemas Comunes

### Error: "ODBC Driver 17 for SQL Server not found"
**Solución:** Instalar ODBC Driver 17 for SQL Server desde Microsoft

### Error: "Login failed for user"
**Solución:** Verificar que tu usuario de Windows tenga permisos en SQL Server y en la base de datos `NeptunoMedicalAutomatico`

### Error: "Database does not exist"
**Solución:** Verificar que la base de datos `NeptunoMedicalAutomatico` exista en SQL Server

### Error: "Cannot connect to server"
**Solución:** Verificar que SQL Server esté ejecutándose y el puerto 1433 esté abierto

### Error: "Invalid object name"
**Solución:** Verificar que las tablas se hayan creado correctamente ejecutando el script SQL

### Error: "Access denied" o "Permission denied"
**Solución:** Verificar que tu usuario de Windows tenga permisos de lectura/escritura en la base de datos `NeptunoMedicalAutomatico`

### Error: "Conversion failed when converting from a character string to uniqueidentifier"
**Solución:** El script de migración maneja automáticamente la conversión de IDs. Si persiste, verificar que el script se ejecute correctamente.

## 📞 Soporte

Si encuentras problemas durante la migración:

1. **Revisar los logs del script de migración**
2. **Verificar la conectividad a ambas bases de datos**
3. **Comprobar que las tablas existan en SQL Server**
4. **Revisar permisos de usuario de Windows en SQL Server**
5. **Verificar que la base de datos `NeptunoMedicalAutomatico` exista y sea accesible**
6. **Verificar que las claves primarias sean de tipo `uniqueidentifier`**

## ✅ Checklist de Migración

- [ ] Backup de PostgreSQL realizado
- [ ] SQL Server instalado y configurado
- [ ] ODBC Driver 17 instalado
- [ ] Base de datos `NeptunoMedicalAutomatico` creada en SQL Server
- [ ] Usuario de Windows con permisos en la base de datos
- [ ] Script de creación de tablas ejecutado (con uniqueidentifier)
- [ ] Variables de entorno configuradas para SQL Server
- [ ] Datos migrados exitosamente (IDs convertidos a GUIDs)
- [ ] Aplicación probada y funcionando
- [ ] Dependencias de PostgreSQL removidas
- [ ] Cambios commiteados al repositorio

---

**¡Migración completada! Tu aplicación ahora usa SQL Server con la base de datos `NeptunoMedicalAutomatico`, autenticación Windows y claves primarias `uniqueidentifier`.**
