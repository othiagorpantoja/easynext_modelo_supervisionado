@echo off
echo ========================================
echo INSTALANDO DEPENDENCIAS DO PROJETO
echo ========================================
echo.

echo Verificando Python...
py --version
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    echo Por favor, instale o Python primeiro.
    pause
    exit /b 1
)

echo.
echo Instalando bibliotecas necessarias...
echo.

echo [1/6] Instalando scikit-learn...
py -m pip install scikit-learn
if %errorlevel% neq 0 (
    echo ERRO ao instalar scikit-learn
    pause
    exit /b 1
)

echo [2/6] Instalando pandas...
py -m pip install pandas
if %errorlevel% neq 0 (
    echo ERRO ao instalar pandas
    pause
    exit /b 1
)

echo [3/6] Instalando numpy...
py -m pip install numpy
if %errorlevel% neq 0 (
    echo ERRO ao instalar numpy
    pause
    exit /b 1
)

echo [4/6] Instalando matplotlib...
py -m pip install matplotlib
if %errorlevel% neq 0 (
    echo ERRO ao instalar matplotlib
    pause
    exit /b 1
)

echo [5/6] Instalando seaborn...
py -m pip install seaborn
if %errorlevel% neq 0 (
    echo ERRO ao instalar seaborn
    pause
    exit /b 1
)

echo [6/6] Instalando jupyter...
py -m pip install jupyter
if %errorlevel% neq 0 (
    echo ERRO ao instalar jupyter
    pause
    exit /b 1
)

echo.
echo ========================================
echo INSTALACAO CONCLUIDA COM SUCESSO!
echo ========================================
echo.
echo Agora voce pode executar:
echo   py modelo_supervisionado_iris.py
echo   py exemplo_interativo.py
echo.
pause
