"""
Exemplos de uso da API de boletos para o banco Sicoob
Baseado nos dados reais do boletoSicoob_skippers.py

Execute a API primeiro: python app.py
"""
import requests
import base64
from datetime import date, timedelta

# URL base da API
BASE_URL = "http://localhost:5000/api"


def exemplo_1_gerar_boleto_sicoob_json():
    """Exemplo 1: Gerar boleto Sicoob e receber apenas dados em JSON

    Baseado nos dados reais da ESCOLA SKIPPER'S
    """
    print("\n=== EXEMPLO 1: Gerar Boleto Sicoob (JSON) ===")

    dados = {
        "codigo_banco": "756",  # Sicoob
        "formato": "json",

        # Dados do cedente (empresa)
        "cedente": "Escola Exemplo de Educacao Infantil LTDA",
        "cedente_documento": "11.222.333/0001-81",
        "cedente_endereco": "Rua das Escolas, 100 - Centro - Cidade Teste/MG - CEP: 12345-678",
        "agencia_cedente": "3175",
        "conta_cedente": "1063679",

        # Dados específicos do Sicoob
        "codigo_beneficiario": "559610",  # Campo específico do Sicoob
        "carteira": "1",  # Carteira simples

        # Dados do sacado (cliente)
        "sacado": [
            "Empresa Teste LTDA - CNPJ: 11.444.777/0001-61",
            "RUA EXEMPLO, 456 - CENTRO",
            "Cidade Teste - MG - CEP: 12345-678"
        ],

        # Dados do boleto
        "numero_documento": "2126",
        "nosso_numero": "139",
        "valor_documento": 1389.50,
        "data_vencimento": "2025-11-05",
        "data_documento": "2025-10-21",
        "data_processamento": "2025-10-21",

        # Instruções
        "instrucoes": [
            "Mensalidade - 2 Periodo B - 11a",
            "Aluno Teste",
            "DESCONTO DE R$ 69,48 ATE 05/11/2025",
            "APOS VENCIMENTO MULTA DE R$ 27,79",
            "APOS VENCIMENTO JUROS DE R$ 0,48 AO DIA",
        ],

        # Demonstrativo
        "demonstrativo": [
            "Mensalidade - 2 Periodo B - 11a",
            "Aluno Teste",
        ]
    }

    response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)

    if response.status_code == 200:
        result = response.json()
        print("✓ Boleto Sicoob gerado com sucesso!")
        print(f"  Linha digitável: {result['dados']['linha_digitavel']}")
        print(f"  Código de barras: {result['dados']['codigo_barras']}")
        print(f"  Nosso número: {result['dados']['nosso_numero_formatado']}")
        print(f"  Valor: R$ {result['dados']['valor_documento']}")
        print(f"\n  Linha digitável esperada: 75691.31753 01055.961005 00013.980016 1 12560000138950")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_2_gerar_boleto_sicoob_com_pdf():
    """Exemplo 2: Gerar boleto Sicoob com PDF em base64"""
    print("\n=== EXEMPLO 2: Gerar Boleto Sicoob com PDF ===")

    dados = {
        "codigo_banco": "756",  # Sicoob
        "formato": "pdf",

        "cedente": "Escola Exemplo de Educacao Infantil LTDA",
        "cedente_documento": "11.222.333/0001-81",
        "cedente_endereco": "Rua das Escolas, 100 - Centro - Cidade Teste/MG",
        "agencia_cedente": "3175",
        "conta_cedente": "1063679",
        "codigo_beneficiario": "559610",
        "carteira": "1",

        "sacado": [
            "Empresa Teste LTDA",
            "RUA EXEMPLO, 456",
            "Cidade Teste - MG"
        ],

        "numero_documento": "2126",
        "nosso_numero": "139",
        "valor_documento": 1389.50,
        "data_vencimento": "2025-11-05",

        "instrucoes": [
            "Mensalidade - 2 Periodo B - 11a",
            "DESCONTO DE R$ 69,48 ATE 05/11/2025",
            "APOS VENCIMENTO MULTA DE R$ 27,79",
        ],
    }

    response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)

    if response.status_code == 200:
        result = response.json()
        print("✓ Boleto Sicoob gerado com sucesso!")

        # Salvar PDF
        if "pdf_base64" in result:
            pdf_data = base64.b64decode(result["pdf_base64"])
            filename = f"boleto_sicoob_{result['dados']['numero_documento']}.pdf"
            with open(filename, "wb") as f:
                f.write(pdf_data)
            print(f"  PDF salvo em: {filename}")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_3_baixar_pdf_direto_sicoob():
    """Exemplo 3: Baixar PDF do Sicoob diretamente"""
    print("\n=== EXEMPLO 3: Baixar PDF Sicoob Direto ===")

    dados = {
        "codigo_banco": "756",  # Sicoob

        "cedente": "Loja Virtual Sicoob",
        "cedente_documento": "55.666.777/0001-88",
        "agencia_cedente": "3175",
        "conta_cedente": "1063679",
        "codigo_beneficiario": "559610",
        "carteira": "1",

        "sacado": "Cliente da Loja Virtual",
        "sacado_documento": "555.666.777-88",

        "numero_documento": "9999",
        "nosso_numero": "999",
        "valor_documento": 250.00,
        "data_vencimento": (date.today() + timedelta(days=30)).strftime("%Y-%m-%d"),
    }

    response = requests.post(f"{BASE_URL}/boleto/pdf", json=dados)

    if response.status_code == 200:
        filename = "boleto_sicoob_direto.pdf"
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"✓ PDF baixado: {filename}")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_4_gerar_html_sicoob():
    """Exemplo 4: Gerar boleto Sicoob em HTML"""
    print("\n=== EXEMPLO 4: Gerar Boleto Sicoob em HTML ===")

    dados = {
        "codigo_banco": "756",  # Sicoob

        "cedente": "Comercio Sicoob ABC",
        "cedente_documento": "99.888.777/0001-66",
        "agencia_cedente": "3175",
        "conta_cedente": "1063679",
        "codigo_beneficiario": "559610",
        "carteira": "1",

        "sacado": "Cliente HTML",
        "sacado_documento": "999.888.777-66",

        "numero_documento": "7777",
        "nosso_numero": "777",
        "valor_documento": 99.90,
        "data_vencimento": (date.today() + timedelta(days=15)).strftime("%Y-%m-%d")
    }

    response = requests.post(f"{BASE_URL}/boleto/html", json=dados)

    if response.status_code == 200:
        filename = "boleto_sicoob.html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(response.text)
        print(f"✓ HTML salvo: {filename}")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_5_comparar_linha_digitavel():
    """Exemplo 5: Comparar linha digitável gerada com a esperada"""
    print("\n=== EXEMPLO 5: Validar Linha Digitável ===")

    # Dados exatos do boleto real da ESCOLA SKIPPER'S
    dados = {
        "codigo_banco": "756",
        "formato": "json",

        "cedente": "Escola Exemplo de Educacao Infantil LTDA",
        "cedente_documento": "11.222.333/0001-81",
        "agencia_cedente": "3175",
        "conta_cedente": "1063679",
        "codigo_beneficiario": "559610",
        "carteira": "1",

        "sacado": "Empresa Teste LTDA",

        "numero_documento": "2126",
        "nosso_numero": "139",
        "valor_documento": 1389.50,
        "data_vencimento": "2025-11-05",
    }

    response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)

    if response.status_code == 200:
        result = response.json()
        linha_gerada = result['dados']['linha_digitavel']
        linha_esperada = '75691.31753 01055.961005 00013.980016 1 12560000138950'

        print(f"Linha gerada:   {linha_gerada}")
        print(f"Linha esperada: {linha_esperada}")

        if linha_gerada == linha_esperada:
            print("✓ Linha digitável confere com o boleto real!")
        else:
            print("✗ Linha digitável não confere!")
    else:
        print(f"✗ Erro: {response.json()}")


if __name__ == "__main__":
    print("=" * 70)
    print("EXEMPLOS DE USO DA API DE BOLETOS - SICOOB")
    print("=" * 70)
    print("\nCertifique-se de que a API está rodando: python app.py")
    print("\nPressione Ctrl+C para cancelar a qualquer momento")

    try:
        # Verificar se a API está rodando
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=2)
            if response.status_code == 200:
                print("\n✓ API está rodando!\n")
            else:
                print("\n✗ API retornou status inesperado")
                exit(1)
        except requests.exceptions.RequestException:
            print("\n✗ API não está rodando. Execute: python app.py")
            exit(1)

        # Executar exemplos
        exemplo_1_gerar_boleto_sicoob_json()
        exemplo_2_gerar_boleto_sicoob_com_pdf()
        exemplo_3_baixar_pdf_direto_sicoob()
        exemplo_4_gerar_html_sicoob()
        exemplo_5_comparar_linha_digitavel()

        print("\n" + "=" * 70)
        print("TODOS OS EXEMPLOS EXECUTADOS!")
        print("=" * 70)

    except KeyboardInterrupt:
        print("\n\nExecução cancelada pelo usuário")
    except Exception as e:
        print(f"\n✗ Erro: {e}")
