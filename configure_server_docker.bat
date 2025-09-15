@echo off
echo ========================================
echo Configuracion de Docker para Servidor
echo ========================================

echo.
echo 1. Deteniendo contenedores existentes...
docker-compose down

echo.
echo 2. Verificando configuracion actual...
echo DB_HOST actual: DESKTOP-BO3S185
echo.

echo 3. Necesitamos actualizar la configuracion en docker-compose.yml
echo.
echo Por favor, ejecuta estos comandos para configurar:
echo.
echo a) Obtener el nombre del servidor SQL:
echo    sqlcmd -L
echo.
echo b) Obtener la IP del servidor:
echo    ipconfig ^| findstr "IPv4"
echo.
echo c) Probar conexion local:
echo    sqlcmd -S localhost -U sa -P "M@st3r2023" -Q "SELECT @@VERSION"
echo.
echo d) Si funciona localhost, usar:
echo    DB_HOST=localhost
echo.
echo e) Si no funciona localhost, usar la IP:
echo    DB_HOST=[IP_DEL_SERVIDOR]
echo.

echo ========================================
echo Siguiente paso: Actualizar docker-compose.yml
echo ========================================
pause

