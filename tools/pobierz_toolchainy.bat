@echo off
REM ============================================================================
REM  UWAGA: to skrypt HISTORYCZNY - pobiera TYLKO Kotlin i PGlite.
REM  Nie ma w nim kompilatorow C/C++ ani Node.js.
REM
REM  Pelny toolkit (C, C++, Node, PostgreSQL) pobiera:
REM      Uruchom-Windows.bat --tylko-narzedzia
REM  albo:
REM      python tools\przygotuj_narzedzia.py
REM ============================================================================
REM Pobiera lokalne toolchainy dla zadan Kotlin i PostgreSQL (Windows).
REM Uruchom RAZ w katalogu glownym projektu: tools\pobierz_toolchainy.bat
setlocal
cd /d "%~dp0.."

echo [1/2] Kotlin compiler 2.0.21 ...
if exist tools\kotlinc\bin\kotlinc.bat (
    echo    juz jest - pomijam
) else (
    powershell -NoProfile -Command "Invoke-WebRequest -Uri 'https://github.com/JetBrains/kotlin/releases/download/v2.0.21/kotlin-compiler-2.0.21.zip' -OutFile '$env:TEMP\kotlin.zip'" || goto :err
    powershell -NoProfile -Command "Expand-Archive -Force '$env:TEMP\kotlin.zip' 'tools'" || goto :err
)

echo [2/2] PostgreSQL przez PGlite (WASM) ...
where node >nul 2>nul
if errorlevel 1 (
    echo    BRAK Node.js - zadania PostgreSQL beda pomijane ^(nie zerowane^).
    echo    Zainstaluj Node 18+ z https://nodejs.org i uruchom ten skrypt ponownie.
    goto :done
)
if exist tools\pg\node_modules\@electric-sql\pglite (
    echo    juz jest - pomijam
) else (
    pushd tools\pg
    call npm install --no-audit --no-fund || (popd & goto :err)
    popd
)

:done
echo.
echo Gotowe. Sprawdz: py -m localbench doctor --models-file models.lmstudio.yaml
exit /b 0

:err
echo.
echo BLAD pobierania. Zadania Kotlin/PostgreSQL beda POMIJANE, nie zerowane.
exit /b 1
