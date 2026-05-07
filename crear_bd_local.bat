@echo off
title Crear Base de Datos Local - CGeek
color 0b

echo ========================================================
echo   Creando y Configurando Base de Datos Local (SQLite)
echo ========================================================
echo.
echo Aplicando migraciones necesarias...
python manage.py makemigrations
python manage.py makemigrations cgeek_app
python manage.py migrate

echo.
echo ========================================================
echo   Insertando Datos Iniciales (Seed)
echo ========================================================
echo.
python seed_sqlite.py

echo.
echo Proceso finalizado. Ahora puedes iniciar el servidor y loguearte.
echo Usuario: admin
echo Password: password
pause
