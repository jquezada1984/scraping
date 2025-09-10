-- Script simple para agregar la columna BotonEnvio
USE NeptunoMedicalAutomatico;

-- Agregar la nueva columna
ALTER TABLE informacion_capturada 
ADD BotonEnvio NVARCHAR(500) NULL;

-- Actualizar registros existentes con un valor por defecto
UPDATE informacion_capturada 
SET BotonEnvio = 'button[type="submit"]' 
WHERE BotonEnvio IS NULL;

-- Hacer la columna NOT NULL después de actualizar
ALTER TABLE informacion_capturada 
ALTER COLUMN BotonEnvio NVARCHAR(500) NOT NULL;

-- Agregar valor por defecto
ALTER TABLE informacion_capturada 
ADD CONSTRAINT DF_informacion_capturada_BotonEnvio 
DEFAULT 'button[type="submit"]' FOR BotonEnvio;

PRINT '✅ Columna BotonEnvio agregada exitosamente';

