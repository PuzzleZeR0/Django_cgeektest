@echo off
title CGeek - Tunel Ngrok PWA
color 0a

echo ========================================================
echo   Iniciando modulo HTTPS (Ngrok) para PWA
echo ========================================================
echo.
echo Este script creara un tunel seguro a tu servidor Django (8000).
echo Copia el link 'Forwarding' (el que empieza con https://) en 
echo tu celular para entrar e instalar la PWA de CGeek.
echo.
ngrok http 8000
pause
