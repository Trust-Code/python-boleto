#!/bin/bash
# Script rápido para testar a API de boletos Sicoob
# Uso: ./quick_test.sh

API_URL="http://localhost:5000/api"

echo "=========================================="
echo "🧪 TESTE RÁPIDO - API BOLETOS SICOOB"
echo "=========================================="
echo ""

# 1. Health Check
echo "1️⃣  Verificando API (Health Check)..."
curl -s "$API_URL/health" | python -m json.tool
echo ""
echo ""

# 2. Listar Bancos
echo "2️⃣  Listando bancos disponíveis..."
curl -s "$API_URL/bancos" | python -m json.tool
echo ""
echo ""

# 3. Gerar Boleto Básico
echo "3️⃣  Gerando boleto básico (JSON)..."
curl -s -X POST "$API_URL/boleto/gerar" \
  -H "Content-Type: application/json" \
  -d '{
    "codigo_banco": "756",
    "formato": "json",
    "cedente": "Empresa Teste LTDA",
    "cedente_documento": "11.222.333/0001-81",
    "agencia_cedente": "3175",
    "conta_cedente": "1063679",
    "codigo_beneficiario": "559610",
    "carteira": "1",
    "sacado": "Cliente Teste",
    "numero_documento": "123",
    "nosso_numero": "140",
    "valor_documento": 100.00,
    "data_vencimento": "2025-12-31"
  }' | python -m json.tool

echo ""
echo ""
echo "=========================================="
echo "✅ Teste concluído!"
echo "=========================================="
echo ""
echo "💡 Dicas:"
echo "   - Para testar todos os exemplos: python test_all_examples.py"
echo "   - Para baixar PDF: curl -X POST $API_URL/boleto/pdf -d @exemplos_json/02_com_pdf.json -o boleto.pdf"
echo ""
