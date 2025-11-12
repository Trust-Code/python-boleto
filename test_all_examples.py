#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para testar todos os exemplos JSON da pasta exemplos_json/
Facilita testar múltiplos cenários de uma vez
"""

import json
import requests
import os
from pathlib import Path

# Configurações
API_BASE_URL = "http://localhost:5000/api"
EXAMPLES_DIR = Path(__file__).parent / "exemplos_json"

def test_api_health():
    """Verifica se a API está rodando"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ API está rodando!")
            return True
        else:
            print(f"❌ API retornou status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Erro: API não está rodando. Inicie com: python api/app.py")
        return False
    except Exception as e:
        print(f"❌ Erro ao conectar na API: {e}")
        return False

def test_example_file(file_path):
    """Testa um arquivo JSON de exemplo"""
    filename = os.path.basename(file_path)

    print(f"\n{'='*60}")
    print(f"📄 Testando: {filename}")
    print(f"{'='*60}")

    try:
        # Lê o arquivo JSON
        with open(file_path, 'r', encoding='utf-8') as f:
            payload = json.load(f)

        print(f"📝 Payload carregado:")
        print(f"   - Banco: {payload.get('codigo_banco')}")
        print(f"   - Formato: {payload.get('formato', 'json')}")
        print(f"   - Cedente: {payload.get('cedente')}")
        print(f"   - Nosso Número: {payload.get('nosso_numero')}")
        print(f"   - Valor: R$ {payload.get('valor_documento')}")

        # Envia para a API
        print(f"\n🚀 Enviando requisição para API...")
        response = requests.post(
            f"{API_BASE_URL}/boleto/gerar",
            json=payload,
            timeout=30
        )

        # Analisa resposta
        if response.status_code == 200:
            data = response.json()

            if data.get('sucesso'):
                print(f"✅ Boleto gerado com sucesso!")

                # Mostra dados principais
                dados = data.get('dados', {})
                print(f"\n📊 Dados do boleto:")
                print(f"   - Linha Digitável: {dados.get('linha_digitavel')}")
                print(f"   - Código de Barras: {dados.get('codigo_barras')}")
                print(f"   - Nosso Número (formatado): {dados.get('nosso_numero_formatado')}")
                print(f"   - Valor: R$ {dados.get('valor_documento')}")

                # Verifica se tem PDF/HTML
                if 'pdf_base64' in data:
                    pdf_size = len(data['pdf_base64'])
                    print(f"   - PDF Base64: Sim ({pdf_size} caracteres)")

                if 'html' in data:
                    html_size = len(data['html'])
                    print(f"   - HTML: Sim ({html_size} caracteres)")

                return True
            else:
                print(f"❌ Erro ao gerar boleto: {data.get('erro', 'Erro desconhecido')}")
                return False
        else:
            print(f"❌ Erro HTTP {response.status_code}")
            try:
                error_data = response.json()
                print(f"   Mensagem: {error_data.get('erro', 'Sem mensagem')}")
            except:
                print(f"   Resposta: {response.text[:200]}")
            return False

    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {file_path}")
        return False
    except json.JSONDecodeError as e:
        print(f"❌ Erro ao ler JSON: {e}")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def main():
    """Executa os testes"""
    print("="*60)
    print("🧪 TESTE AUTOMATIZADO - API BOLETOS SICOOB")
    print("="*60)

    # Verifica se a API está rodando
    if not test_api_health():
        print("\n⚠️  Inicie a API primeiro:")
        print("   python api/app.py")
        return

    # Procura arquivos JSON na pasta exemplos_json
    if not EXAMPLES_DIR.exists():
        print(f"\n❌ Pasta não encontrada: {EXAMPLES_DIR}")
        return

    json_files = sorted(EXAMPLES_DIR.glob("*.json"))

    if not json_files:
        print(f"\n❌ Nenhum arquivo JSON encontrado em: {EXAMPLES_DIR}")
        return

    print(f"\n📁 Encontrados {len(json_files)} arquivos para testar\n")

    # Testa cada arquivo
    results = []
    for json_file in json_files:
        success = test_example_file(json_file)
        results.append((json_file.name, success))

    # Resumo final
    print(f"\n{'='*60}")
    print("📊 RESUMO DOS TESTES")
    print(f"{'='*60}")

    success_count = sum(1 for _, success in results if success)
    total_count = len(results)

    for filename, success in results:
        status = "✅ PASSOU" if success else "❌ FALHOU"
        print(f"{status} - {filename}")

    print(f"\n{'='*60}")
    print(f"Total: {success_count}/{total_count} testes passaram")
    print(f"{'='*60}")

    if success_count == total_count:
        print("\n🎉 Todos os testes passaram!")
    else:
        print(f"\n⚠️  {total_count - success_count} teste(s) falharam")

if __name__ == "__main__":
    main()
