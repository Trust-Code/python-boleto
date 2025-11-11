"""
Exemplos de uso da API de boletos
Execute a API primeiro: python app.py
"""
import requests
import base64
from datetime import date, timedelta

# URL base da API
BASE_URL = "http://localhost:5000/api"


def exemplo_1_listar_bancos():
    """Exemplo 1: Listar todos os bancos disponíveis"""
    print("\n=== EXEMPLO 1: Listar Bancos ===")
    response = requests.get(f"{BASE_URL}/bancos")
    result = response.json()

    print(f"Bancos disponíveis: {len(result['bancos'])}")
    for banco in result['bancos']:
        print(f"  - {banco['codigo']}: {banco['nome']}")


def exemplo_2_gerar_boleto_json():
    """Exemplo 2: Gerar boleto e receber apenas dados em JSON"""
    print("\n=== EXEMPLO 2: Gerar Boleto (JSON) ===")

    dados = {
        "codigo_banco": "237",  # Bradesco
        "formato": "json",

        # Dados do cedente (empresa)
        "cedente": "Empresa ACME LTDA",
        "cedente_documento": "12.345.678/0001-00",
        "cedente_endereco": "Rua Exemplo, 123 - Centro - São Paulo/SP",
        "agencia_cedente": "1234",
        "conta_cedente": "56789-0",

        # Dados do sacado (cliente)
        "sacado": "João da Silva",
        "sacado_documento": "123.456.789-00",
        "sacado_endereco": "Rua do Cliente, 456 - Apto 10",
        "sacado_cidade": "São Paulo",
        "sacado_uf": "SP",
        "sacado_cep": "01234-567",

        # Dados do boleto
        "numero_documento": "12345",
        "nosso_numero": "98765",
        "valor_documento": 150.00,
        "data_vencimento": (date.today() + timedelta(days=30)).strftime("%Y-%m-%d"),
        "data_documento": date.today().strftime("%Y-%m-%d"),
        "data_processamento": date.today().strftime("%Y-%m-%d"),

        # Configurações
        "carteira": "06",
        "especie": "R$",
        "especie_documento": "DM",
        "aceite": "N",
        "local_pagamento": "Pagável em qualquer banco até o vencimento",

        # Instruções
        "instrucoes": [
            "Não receber após o vencimento",
            "Multa de 2% após o vencimento",
            "Juros de 0,033% ao dia"
        ],

        # Demonstrativo
        "demonstrativo": [
            "Pagamento de serviços de consultoria",
            "Referente ao contrato 12345",
            "Período: Novembro/2025"
        ]
    }

    response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)

    if response.status_code == 200:
        result = response.json()
        print("✓ Boleto gerado com sucesso!")
        print(f"  Linha digitável: {result['dados']['linha_digitavel']}")
        print(f"  Código de barras: {result['dados']['codigo_barras']}")
        print(f"  Nosso número: {result['dados']['nosso_numero_formatado']}")
        print(f"  Valor: R$ {result['dados']['valor_documento']}")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_3_gerar_boleto_com_pdf():
    """Exemplo 3: Gerar boleto com PDF em base64"""
    print("\n=== EXEMPLO 3: Gerar Boleto com PDF ===")

    dados = {
        "codigo_banco": "341",  # Itaú
        "formato": "pdf",

        "cedente": "Tech Solutions LTDA",
        "cedente_documento": "98.765.432/0001-00",
        "agencia_cedente": "0123",
        "conta_cedente": "45678-9",

        "sacado": "Maria Santos",
        "sacado_documento": "987.654.321-00",

        "numero_documento": "54321",
        "nosso_numero": "12345678",
        "valor_documento": 250.50,
        "data_vencimento": (date.today() + timedelta(days=15)).strftime("%Y-%m-%d"),

        "carteira": "175"
    }

    response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)

    if response.status_code == 200:
        result = response.json()
        print("✓ Boleto gerado com sucesso!")

        # Salvar PDF
        if "pdf_base64" in result:
            pdf_data = base64.b64decode(result["pdf_base64"])
            filename = f"boleto_{result['dados']['numero_documento']}.pdf"
            with open(filename, "wb") as f:
                f.write(pdf_data)
            print(f"  PDF salvo em: {filename}")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_4_baixar_pdf_direto():
    """Exemplo 4: Baixar PDF diretamente"""
    print("\n=== EXEMPLO 4: Baixar PDF Direto ===")

    dados = {
        "codigo_banco": "001",  # Banco do Brasil

        "cedente": "Comércio XYZ LTDA",
        "cedente_documento": "11.222.333/0001-44",
        "agencia_cedente": "4567",
        "conta_cedente": "12345-6",

        "sacado": "Pedro Oliveira",
        "sacado_documento": "111.222.333-44",

        "numero_documento": "99999",
        "nosso_numero": "88888888",
        "valor_documento": 500.00,
        "data_vencimento": (date.today() + timedelta(days=45)).strftime("%Y-%m-%d"),

        "convenio": "1234567"
    }

    response = requests.post(f"{BASE_URL}/boleto/pdf", json=dados)

    if response.status_code == 200:
        filename = "boleto_bb.pdf"
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"✓ PDF baixado: {filename}")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_5_gerar_html():
    """Exemplo 5: Gerar boleto em HTML"""
    print("\n=== EXEMPLO 5: Gerar Boleto em HTML ===")

    dados = {
        "codigo_banco": "033",  # Santander

        "cedente": "Loja Virtual ABC",
        "cedente_documento": "55.666.777/0001-88",
        "agencia_cedente": "9876",
        "conta_cedente": "54321-0",

        "sacado": "Ana Costa",
        "sacado_documento": "555.666.777-88",

        "numero_documento": "77777",
        "nosso_numero": "66666666",
        "valor_documento": 99.90,
        "data_vencimento": (date.today() + timedelta(days=7)).strftime("%Y-%m-%d")
    }

    response = requests.post(f"{BASE_URL}/boleto/html", json=dados)

    if response.status_code == 200:
        filename = "boleto_santander.html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(response.text)
        print(f"✓ HTML salvo: {filename}")
    else:
        print(f"✗ Erro: {response.json()}")


def exemplo_6_multiplos_bancos():
    """Exemplo 6: Gerar boletos para múltiplos bancos"""
    print("\n=== EXEMPLO 6: Gerar Boletos Múltiplos Bancos ===")

    bancos = [
        {"codigo": "237", "nome": "Bradesco", "carteira": "06"},
        {"codigo": "341", "nome": "Itaú", "carteira": "175"},
        {"codigo": "033", "nome": "Santander", "carteira": "101"},
    ]

    for banco in bancos:
        dados = {
            "codigo_banco": banco["codigo"],
            "formato": "json",

            "cedente": "Empresa Multi-Banco LTDA",
            "cedente_documento": "99.888.777/0001-66",
            "agencia_cedente": "1111",
            "conta_cedente": "22222-3",

            "sacado": "Cliente Teste",
            "sacado_documento": "999.888.777-66",

            "numero_documento": f"{banco['codigo']}-001",
            "nosso_numero": "11111111",
            "valor_documento": 100.00,
            "data_vencimento": (date.today() + timedelta(days=30)).strftime("%Y-%m-%d"),

            "carteira": banco["carteira"]
        }

        response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)

        if response.status_code == 200:
            result = response.json()
            print(f"✓ {banco['nome']}: {result['dados']['linha_digitavel']}")
        else:
            print(f"✗ {banco['nome']}: Erro - {response.json()}")


def exemplo_7_tratamento_erros():
    """Exemplo 7: Tratamento de erros"""
    print("\n=== EXEMPLO 7: Tratamento de Erros ===")

    # Teste 1: Banco inválido
    print("Teste 1: Banco inválido")
    dados = {"codigo_banco": "999"}
    response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)
    print(f"  Status: {response.status_code}")
    print(f"  Mensagem: {response.json()['erro']}")

    # Teste 2: Data inválida
    print("\nTeste 2: Data em formato inválido")
    dados = {
        "codigo_banco": "237",
        "cedente": "Teste",
        "agencia_cedente": "1234",
        "conta_cedente": "56789",
        "sacado": "Teste",
        "numero_documento": "123",
        "nosso_numero": "456",
        "valor_documento": 100,
        "data_vencimento": "data-invalida",
        "carteira": "06"
    }
    response = requests.post(f"{BASE_URL}/boleto/gerar", json=dados)
    print(f"  Status: {response.status_code}")
    print(f"  Mensagem: {response.json()['erro']}")


if __name__ == "__main__":
    print("=" * 60)
    print("EXEMPLOS DE USO DA API DE BOLETOS")
    print("=" * 60)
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
        exemplo_1_listar_bancos()
        exemplo_2_gerar_boleto_json()
        exemplo_3_gerar_boleto_com_pdf()
        exemplo_4_baixar_pdf_direto()
        exemplo_5_gerar_html()
        exemplo_6_multiplos_bancos()
        exemplo_7_tratamento_erros()

        print("\n" + "=" * 60)
        print("TODOS OS EXEMPLOS EXECUTADOS!")
        print("=" * 60)

    except KeyboardInterrupt:
        print("\n\nExecução cancelada pelo usuário")
    except Exception as e:
        print(f"\n✗ Erro: {e}")
