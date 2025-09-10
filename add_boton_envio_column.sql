-- Script para agregar la columna BotonEnvio a la tabla informacion_capturada
-- Ejecutar en SQL Server Management Studio

USE NeptunoMedicalAutomatico;
GO

-- Agregar la nueva columna
ALTER TABLE informacion_capturada 
ADD BotonEnvio NVARCHAR(500) NOT NULL DEFAULT 'button[type="submit"]';

-- Actualizar registros existentes con un valor por defecto
UPDATE informacion_capturada 
SET BotonEnvio = 'button[type="submit"]' 
WHERE BotonEnvio IS NULL OR BotonEnvio = '';

-- Crear índice para mejorar el rendimiento de búsquedas
CREATE INDEX IX_informacion_capturada_boton_envio 
ON informacion_capturada(BotonEnvio);

-- Verificar la estructura actualizada
SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE, COLUMN_DEFAULT
FROM INFORMATION_SCHEMA.COLUMNS 
WHERE TABLE_NAME = 'informacion_capturada'
ORDER BY ORDINAL_POSITION;

PRINT '✅ Columna BotonEnvio agregada exitosamente a la tabla informacion_capturada';
