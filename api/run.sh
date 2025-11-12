#!/bin/bash

# Script para executar a API de boletos

echo "==================================="
echo "API de Geração de Boletos"
echo "==================================="
echo ""

# Verifica se está no diretório correto
if [ ! -f "app.py" ]; then
    echo "❌ Erro: Execute este script do diretório api/"
    exit 1
fi

# Verifica se as dependências estão instaladas
echo "Verificando dependências..."
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Flask não instalado. Instalando dependências..."
    pip install -r requirements.txt
fi

python3 -c "import sys; sys.path.insert(0, '..'); import pyboleto" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ pyboleto não encontrado. Instalando..."
    cd .. && pip install -e . && cd api
fi

echo "✓ Dependências OK"
echo ""

# Define variáveis de ambiente
export FLASK_APP=app.py
export PYTHONPATH=..:$PYTHONPATH

echo "Iniciando API..."
echo "Acesse: http://localhost:5000/api/health"
echo ""
echo "Documentação: http://localhost:5000/api/bancos"
echo ""
echo "Pressione Ctrl+C para parar"
echo ""

# Executa a API
python3 app.py
