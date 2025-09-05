@echo off
echo ========================================
echo INSTALACAO MELHORADA - DEPENDENCIAS
echo ========================================
echo.

echo [1/6] Verificando Python...
py --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ERRO: Python nao encontrado!
    echo.
    echo SOLUCOES:
    echo 1. Instale o Python: https://www.python.org/downloads/
    echo 2. Marque "Add Python to PATH" durante a instalacao
    echo 3. Reinicie o terminal apos a instalacao
    echo.
    pause
    exit /b 1
)

echo ✅ Python encontrado!
py --version

echo.
echo [2/6] Verificando pip...
py -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ERRO: pip nao encontrado!
    echo.
    echo Instalando pip...
    py -m ensurepip --upgrade
    if %errorlevel% neq 0 (
        echo ❌ Falha ao instalar pip
        pause
        exit /b 1
    )
)

echo ✅ pip funcionando!

echo.
echo [3/6] Atualizando pip...
py -m pip install --upgrade pip
if %errorlevel% neq 0 (
    echo ⚠️  Aviso: Falha ao atualizar pip, continuando...
)

echo.
echo [4/6] Instalando dependencias principais...
echo.

echo Instalando numpy...
py -m pip install numpy>=1.24.0
if %errorlevel% neq 0 (
    echo ❌ ERRO ao instalar numpy
    pause
    exit /b 1
)

echo Instalando pandas...
py -m pip install pandas>=2.0.0
if %errorlevel% neq 0 (
    echo ❌ ERRO ao instalar pandas
    pause
    exit /b 1
)

echo Instalando matplotlib...
py -m pip install matplotlib>=3.7.0
if %errorlevel% neq 0 (
    echo ❌ ERRO ao instalar matplotlib
    pause
    exit /b 1
)

echo Instalando seaborn...
py -m pip install seaborn>=0.12.0
if %errorlevel% neq 0 (
    echo ❌ ERRO ao instalar seaborn
    pause
    exit /b 1
)

echo.
echo [5/6] Instalando scikit-learn...
echo Tentando versao mais recente (pre-compilada)...
py -m pip install scikit-learn>=1.4.0
if %errorlevel% neq 0 (
    echo ⚠️  Tentando versao alternativa...
    py -m pip install scikit-learn==1.3.2 --only-binary=all
    if %errorlevel% neq 0 (
        echo ❌ ERRO ao instalar scikit-learn
        echo.
        echo SOLUCOES ALTERNATIVAS:
        echo 1. Instale Microsoft Visual C++ Build Tools
        echo 2. Use conda: conda install scikit-learn
        echo 3. Execute o exemplo_simples.py (nao precisa de scikit-learn)
        echo.
        pause
        exit /b 1
    )
)

echo.
echo [6/6] Instalando dependencias opcionais...
py -m pip install jupyter
if %errorlevel% neq 0 (
    echo ⚠️  Aviso: Jupyter nao instalado, mas nao e obrigatorio
)

echo.
echo ========================================
echo ✅ INSTALACAO CONCLUIDA COM SUCESSO!
echo ========================================
echo.
echo 🚀 Agora voce pode executar:
echo   py exemplo_simples.py
echo   py modelo_supervisionado_iris.py
echo   py exemplo_interativo.py
echo.
echo 📁 Arquivos gerados:
echo   - Graficos PNG com visualizacoes
echo   - Relatorios de performance
echo   - Analises dos modelos
echo.
echo 🎓 Conceitos demonstrados:
echo   - Aprendizado Supervisionado
echo   - Divisao treino/teste
echo   - Arvore de Decisao
echo   - Avaliacao de modelos
echo.
pause
