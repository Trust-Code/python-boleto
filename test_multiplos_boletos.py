#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script de teste para o endpoint /api/boleto/gerar-multiplos
Testa a geração de múltiplos boletos usando drawBoletoCarneDuplo e drawBoleto
"""
import json
import sys
import os

# Adiciona o diretório raiz ao path para importar os módulos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from api.app import app, criar_boleto
from pyboleto.pdf import BoletoPDF
import io


def test_carne_duplo():
    """Testa geração de carnê duplo com 4 boletos (2 páginas)"""
    print("=" * 60)
    print("TESTE 1: Carnê Duplo (drawBoletoCarneDuplo)")
    print("=" * 60)

    # Dados de teste com 4 boletos (número par)
    dados_teste = {
        "tipo_formato": "carne_duplo",
        "formato_saida": "json",
        "boletos": [
            {
                "codigo_banco": "756",
                "cedente": "Loja Teste LTDA",
                "agencia_cedente": "3175",
                "conta_cedente": "1063679",
                "codigo_beneficiario": "559610",
                "carteira": "1",
                "sacado": "Cliente Teste",
                "numero_documento": f"DOC-{i:03d}",
                "nosso_numero": f"{1000 + i}",
                "valor_documento": 100.00,
                "data_vencimento": "2025-12-15"
            }
            for i in range(1, 5)  # 4 boletos
        ]
    }

    with app.test_client() as client:
        response = client.post(
            '/api/boleto/gerar-multiplos',
            data=json.dumps(dados_teste),
            content_type='application/json'
        )

        assert response.status_code == 200, f"Erro: Status {response.status_code}"
        data = response.get_json()

        assert data['sucesso'] == True, "Erro: sucesso != True"
        assert data['total_boletos'] == 4, f"Erro: total_boletos = {data['total_boletos']}, esperado 4"
        assert data['tipo_formato'] == 'carne_duplo', f"Erro: tipo_formato = {data['tipo_formato']}"
        assert len(data['boletos']) == 4, f"Erro: len(boletos) = {len(data['boletos'])}, esperado 4"

        # Verifica se todos os boletos têm linha digitável e código de barras
        for i, boleto in enumerate(data['boletos'], 1):
            assert 'linha_digitavel' in boleto, f"Erro: boleto {i} sem linha_digitavel"
            assert 'codigo_barras' in boleto, f"Erro: boleto {i} sem codigo_barras"
            print(f"✓ Boleto {i}: Linha digitável = {boleto['linha_digitavel'][:20]}...")

        print("\n✅ TESTE 1 PASSOU: Carnê duplo gerado com sucesso!")
        print(f"   Total de boletos: {data['total_boletos']}")
        print(f"   Formato: {data['tipo_formato']}")
        return True


def test_formato_normal():
    """Testa geração de múltiplos boletos formato normal"""
    print("\n" + "=" * 60)
    print("TESTE 2: Formato Normal (drawBoleto)")
    print("=" * 60)

    # Dados de teste com 3 boletos
    dados_teste = {
        "tipo_formato": "normal",
        "formato_saida": "json",
        "boletos": [
            {
                "codigo_banco": "756",
                "cedente": "Academia Teste LTDA",
                "agencia_cedente": "3175",
                "conta_cedente": "1063679",
                "codigo_beneficiario": "559610",
                "carteira": "1",
                "sacado": "Aluno Teste",
                "numero_documento": f"MENS-{i:02d}",
                "nosso_numero": f"{2000 + i}",
                "valor_documento": 150.00,
                "data_vencimento": "2025-12-05"
            }
            for i in range(1, 4)  # 3 boletos
        ]
    }

    with app.test_client() as client:
        response = client.post(
            '/api/boleto/gerar-multiplos',
            data=json.dumps(dados_teste),
            content_type='application/json'
        )

        assert response.status_code == 200, f"Erro: Status {response.status_code}"
        data = response.get_json()

        assert data['sucesso'] == True, "Erro: sucesso != True"
        assert data['total_boletos'] == 3, f"Erro: total_boletos = {data['total_boletos']}, esperado 3"
        assert data['tipo_formato'] == 'normal', f"Erro: tipo_formato = {data['tipo_formato']}"
        assert len(data['boletos']) == 3, f"Erro: len(boletos) = {len(data['boletos'])}, esperado 3"

        # Verifica se todos os boletos têm linha digitável e código de barras
        for i, boleto in enumerate(data['boletos'], 1):
            assert 'linha_digitavel' in boleto, f"Erro: boleto {i} sem linha_digitavel"
            assert 'codigo_barras' in boleto, f"Erro: boleto {i} sem codigo_barras"
            print(f"✓ Boleto {i}: Linha digitável = {boleto['linha_digitavel'][:20]}...")

        print("\n✅ TESTE 2 PASSOU: Formato normal gerado com sucesso!")
        print(f"   Total de boletos: {data['total_boletos']}")
        print(f"   Formato: {data['tipo_formato']}")
        return True


def test_carne_duplo_impar():
    """Testa erro quando carnê duplo recebe número ímpar de boletos"""
    print("\n" + "=" * 60)
    print("TESTE 3: Validação - Carnê duplo com número ímpar de boletos")
    print("=" * 60)

    # Dados de teste com 3 boletos (número ímpar - deve falhar)
    dados_teste = {
        "tipo_formato": "carne_duplo",
        "formato_saida": "json",
        "boletos": [
            {
                "codigo_banco": "756",
                "cedente": "Loja Teste LTDA",
                "agencia_cedente": "3175",
                "conta_cedente": "1063679",
                "codigo_beneficiario": "559610",
                "carteira": "1",
                "sacado": "Cliente Teste",
                "numero_documento": f"DOC-{i:03d}",
                "nosso_numero": f"{3000 + i}",
                "valor_documento": 100.00,
                "data_vencimento": "2025-12-15"
            }
            for i in range(1, 4)  # 3 boletos (ímpar)
        ]
    }

    with app.test_client() as client:
        response = client.post(
            '/api/boleto/gerar-multiplos',
            data=json.dumps(dados_teste),
            content_type='application/json'
        )

        assert response.status_code == 400, f"Erro: Status {response.status_code}, esperado 400"
        data = response.get_json()

        assert 'erro' in data, "Erro: resposta não contém campo 'erro'"
        assert 'par' in data['erro'].lower(), f"Erro: mensagem de erro inesperada: {data['erro']}"

        print(f"✓ Erro detectado corretamente: {data['erro']}")
        print("\n✅ TESTE 3 PASSOU: Validação funcionando corretamente!")
        return True


def test_com_pdf():
    """Testa geração com PDF em Base64"""
    print("\n" + "=" * 60)
    print("TESTE 4: Geração com PDF Base64")
    print("=" * 60)

    # Dados de teste com 2 boletos
    dados_teste = {
        "tipo_formato": "carne_duplo",
        "formato_saida": "pdf",
        "boletos": [
            {
                "codigo_banco": "756",
                "cedente": "Loja Teste LTDA",
                "agencia_cedente": "3175",
                "conta_cedente": "1063679",
                "codigo_beneficiario": "559610",
                "carteira": "1",
                "sacado": "Cliente Teste",
                "numero_documento": f"DOC-{i:03d}",
                "nosso_numero": f"{4000 + i}",
                "valor_documento": 100.00,
                "data_vencimento": "2025-12-15"
            }
            for i in range(1, 3)  # 2 boletos
        ]
    }

    with app.test_client() as client:
        response = client.post(
            '/api/boleto/gerar-multiplos',
            data=json.dumps(dados_teste),
            content_type='application/json'
        )

        assert response.status_code == 200, f"Erro: Status {response.status_code}"
        data = response.get_json()

        assert data['sucesso'] == True, "Erro: sucesso != True"
        assert 'pdf_base64' in data, "Erro: pdf_base64 não encontrado na resposta"
        assert len(data['pdf_base64']) > 0, "Erro: pdf_base64 vazio"

        print(f"✓ PDF gerado com sucesso!")
        print(f"   Tamanho do PDF (Base64): {len(data['pdf_base64'])} caracteres")

        print("\n✅ TESTE 4 PASSOU: PDF gerado com sucesso!")
        return True


def main():
    print("\n" + "🧪" * 30)
    print("TESTE AUTOMATIZADO - ENDPOINT /api/boleto/gerar-multiplos")
    print("🧪" * 30 + "\n")

    try:
        test_carne_duplo()
        test_formato_normal()
        test_carne_duplo_impar()
        test_com_pdf()

        print("\n" + "=" * 60)
        print("✅ TODOS OS TESTES PASSARAM!")
        print("=" * 60 + "\n")
        return 0

    except AssertionError as e:
        print(f"\n❌ TESTE FALHOU: {e}\n")
        return 1
    except Exception as e:
        print(f"\n❌ ERRO INESPERADO: {e}\n")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
