@echo off
REM Znajduje dzialajacy interpreter Pythona na Windows i sprawdza wersje.
REM Uruchom: tools\szukaj_python.bat
setlocal enabledelayedexpansion

echo Szukam Pythona (pomijam zaslepke Microsoft Store)...
echo.

set FOUND=
for %%C in (py python3 python) do (
    where %%C >nul 2>&1
    if !errorlevel! equ 0 (
        %%C -c "import sys; print(sys.version_info[:2])" >nul 2>&1
        if !errorlevel! equ 0 (
            for /f "delims=" %%V in ('%%C -c "import sys; print(sys.version.split()[0])"') do (
                echo   [OK]   %%C  wersja %%V
                if "!FOUND!"=="" set FOUND=%%C
            )
        ) else (
            echo   [zly]  %%C  - to zaslepka Microsoft Store albo nie dziala
        )
    ) else (
        echo   [brak] %%C
    )
)

echo.
if "!FOUND!"=="" (
    echo Nie znalazlem dzialajacego Pythona.
    echo Zainstaluj Python 3.10+ ze strony https://www.python.org/downloads/windows/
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
