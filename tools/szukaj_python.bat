@echo off
REM Znajduje dzialajacy interpreter Pythona na Windows i sprawdza wersje.
REM Uruchom: tools\szukaj_python.bat
setlocal enabledelayedexpansion

echo Szukam Pythona (pomijam zaslepke Microsoft Store)...
echo.

set FOUND=
for %%C in ("python" "python3" "py -3.13" "py -3") do (
    %%~C -c "import sys; sys.exit(sys.version_info < (3, 13))" >nul 2>&1
    if !errorlevel! equ 0 (
        for /f "delims=" %%V in ('%%~C -c "import sys; print(sys.version.split()[0])"') do (
            echo   [OK]   %%~C  wersja %%V
            if "!FOUND!"=="" set "FOUND=%%~C"
        )
    ) else (
        echo   [brak lub wersja ponizej 3.13] %%~C
    )
)

echo.
if "!FOUND!"=="" (
    echo Nie znalazlem dzialajacego Pythona 3.13 lub nowszego.
    echo Zainstaluj Python 3.13+ ze strony https://www.python.org/downloads/windows/
    echo i zaznacz "Add python.exe to PATH" podczas instalacji.
    echo Potem zamknij i otworz ponownie terminal.
    exit /b 1
)

echo Uzywaj tego polecenia zamiast "python":
echo     !FOUND! -m localbench doctor --models-file models.lmstudio.yaml
echo.
echo Instalacja zaleznosci:
echo     !FOUND! -m pip install -r requirements.txt
endlocal
