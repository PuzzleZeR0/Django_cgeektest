@echo off
echo ===================================================
echo CONFIGURACION DE NGROK (Una sola vez)
echo ===================================================
echo 1. Ve a tu navegador y entra a: https://dashboard.ngrok.com/login (Crea una cuenta si no tienes)
echo 2. En el menu izquierdo, busca "Your Authtoken" (Tu Authtoken).
echo 3. Copia el token largo que aparece ahi.
echo.
set /p TOKEN="Pega tu token aqui y presiona ENTER: "
ngrok.exe config add-authtoken %TOKEN%
echo.
echo Listo! Token guardado correctamente.
echo Ahora puedes cerrar esta ventana y ejecutar "levantar_tunel.bat"
pause
