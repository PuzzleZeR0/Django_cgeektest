@echo off
title CGeek - Servidor Django PWA
color 0c

echo ========================================================
echo   Iniciando el Servidor Web (Django) para CGeek
echo ========================================================
echo.
echo Tu sistema esta arrancando en modo MVT (Django).
echo Para abrirlo en tu computadora, ve a tu navegador y escribe:
echo http://localhost:8000
echo.
echo Para abrirlo en el celular como PWA, debes encender Ngrok
echo configurandolo para el puerto 8000: (ngrok http 8000)
echo.

python manage.py runserver 0.0.0.0:8000
pause
