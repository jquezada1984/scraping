USE [NeptunoMedicalAutomatico]
GO

-- Crear tabla consulta_poliza
CREATE TABLE consulta_poliza (
    IdConsulta UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID() PRIMARY KEY,
    NombreAseguradora NVARCHAR(200) NOT NULL,
    CedulaCliente NVARCHAR(20) NOT NULL,
    NombreCliente NVARCHAR(200) NOT NULL,
    Estado NVARCHAR(50) NOT NULL DEFAULT 'PENDIENTE',
    Resultado NTEXT NULL,
    FechaCreacion DATETIME NOT NULL DEFAULT GETDATE(),
    FechaProcesamiento DATETIME NULL,
    Error NTEXT NULL
);
GO

-- Crear índices para optimizar consultas
CREATE INDEX IX_consulta_poliza_estado ON consulta_poliza(Estado);
CREATE INDEX IX_consulta_poliza_fecha_creacion ON consulta_poliza(FechaCreacion);
CREATE INDEX IX_consulta_poliza_cedula ON consulta_poliza(CedulaCliente);
CREATE INDEX IX_consulta_poliza_aseguradora ON consulta_poliza(NombreAseguradora);
GO

-- Insertar datos de ejemplo
INSERT INTO consulta_poliza (NombreAseguradora, CedulaCliente, NombreCliente, Estado, FechaCreacion) VALUES
('PAN AMERICAN LIFE DE ECUADOR', '0927149617', 'YURI MARGARITA MUÑOZ MACIAS', 'PENDIENTE', GETDATE()),
('PAN AMERICAN LIFE DE ECUADOR', '0917203150', 'PAULA AZAHARA VILLON GRIJALVA', 'PENDIENTE', GETDATE()),
('PAN AMERICAN LIFE DE ECUADOR', '0918214693', 'NANCY ROSALINA TUBAY LINO', 'PENDIENTE', GETDATE()),
('PAN AMERICAN LIFE DE ECUADOR', '0912097342', 'RONNAL EULOGIO MONTOYA ZAMORA', 'PENDIENTE', GETDATE());
GO

PRINT 'Tabla consulta_poliza creada exitosamente'
PRINT 'Datos de ejemplo insertados'
PRINT 'Índices creados para optimizar consultas'


