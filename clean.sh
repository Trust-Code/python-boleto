#!/bin/bash
# Script de limpeza do ambiente de desenvolvimento python-boleto

echo "🧹 Limpando arquivos de build..."
rm -rf build/ dist/ *.egg-info/ .eggs/

echo "🧹 Limpando cache Python..."
find . -type f -name '*.pyc' -delete
find . -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null

echo "🧹 Limpando cache de testes..."
rm -rf .pytest_cache/ htmlcov/ .coverage coverage.xml

echo "🧹 Limpando arquivos temporários..."
find . -type f -name '*~' -delete
find . -type f -name '*.bak' -delete

echo "✅ Limpeza concluída!"
