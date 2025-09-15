@echo off
echo ========================================
echo Verificando configuracion de SQL Server
echo ========================================

echo.
echo 1. Verificando servicios de SQL Server:
sc query MSSQLSERVER
echo.

echo 2. Verificando instancias de SQL Server:
sqlcmd -L
echo.

echo 3. Verificando conexion local:
sqlcmd -S localhost -E -Q "SELECT @@SERVERNAME, @@VERSION"
echo.

echo 4. Verificando IP del servidor:
ipconfig | findstr "IPv4"
echo.

echo 5. Verificando puerto 1433:
netstat -an | findstr "1433"
echo.

echo ========================================
echo Configuracion completada
echo ========================================
pause

