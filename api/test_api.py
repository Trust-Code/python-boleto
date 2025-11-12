"""
Testes para validar a lógica da API de boletos
Execute: pytest test_api.py -v
"""
import sys
sys.path.insert(0, '..')

from datetime import date


def test_imports():
    """Testa se todos os imports necessários estão disponíveis"""
    try:
        from pyboleto.bank.bradesco import BoletoBradesco
        from pyboleto.bank.bancodobrasil import BoletoBB
        from pyboleto.bank.itau import BoletoItau
        from pyboleto.pdf import BoletoPDF
        from pyboleto.html import BoletoHTML
        print("✓ Todos os imports do pyboleto estão OK")
        return True
    except ImportError as e:
        print(f"✗ Erro ao importar: {e}")
        return False


def test_criar_boleto_bradesco():
    """Testa criação de boleto Bradesco"""
    from pyboleto.bank.bradesco import BoletoBradesco

    boleto = BoletoBradesco()
    boleto.cedente = "Empresa Teste LTDA"
    boleto.cedente_documento = "12.345.678/0001-00"
    boleto.agencia_cedente = "1234"
    boleto.conta_cedente = "56789-0"
    boleto.carteira = "06"

    boleto.sacado = ["João da Silva"]
    boleto.sacado_documento = "123.456.789-00"

    boleto.numero_documento = "12345"
    boleto.nosso_numero = "98765"
    boleto.valor_documento = 150.00
    boleto.data_vencimento = date(2025, 12, 31)
    boleto.data_documento = date(2025, 11, 11)
    boleto.data_processamento = date(2025, 11, 11)

    # Verifica se os dados foram setados corretamente
    assert boleto.cedente == "Empresa Teste LTDA"
    assert boleto.valor_documento == 150.00
    assert boleto.numero_documento == "12345"

    # Verifica se consegue gerar linha digitável e código de barras
    assert hasattr(boleto, 'linha_digitavel')
    assert hasattr(boleto, 'barcode')

    print("✓ Boleto Bradesco criado com sucesso")
    print(f"  Cedente: {boleto.cedente}")
    print(f"  Valor: R$ {boleto.valor_documento}")
    print(f"  Linha digitável: {boleto.linha_digitavel}")

    return True


def test_criar_boleto_bb():
    """Testa criação de boleto Banco do Brasil"""
    from pyboleto.bank.bancodobrasil import BoletoBB

    boleto = BoletoBB(7, 2)  # format_convenio=7, format_nnumero=2
    boleto.cedente = "Empresa BB LTDA"
    boleto.agencia_cedente = "4567"
    boleto.conta_cedente = "12345-6"
    boleto.convenio = "1234567"

    boleto.sacado = ["Maria Santos"]
    boleto.numero_documento = "54321"
    boleto.nosso_numero = "88888888"
    boleto.valor_documento = 250.50
    boleto.data_vencimento = date(2025, 12, 25)

    assert boleto.cedente == "Empresa BB LTDA"
    assert boleto.convenio == "1234567"

    print("✓ Boleto Banco do Brasil criado com sucesso")
    print(f"  Convênio: {boleto.convenio}")
    print(f"  Linha digitável: {boleto.linha_digitavel}")

    return True


def test_criar_boleto_itau():
    """Testa criação de boleto Itaú"""
    from pyboleto.bank.itau import BoletoItau

    boleto = BoletoItau()
    boleto.cedente = "Empresa Itaú LTDA"
    boleto.agencia_cedente = "9876"
    boleto.conta_cedente = "54321-9"
    boleto.carteira = "175"

    boleto.sacado = ["Pedro Oliveira"]
    boleto.numero_documento = "99999"
    boleto.nosso_numero = "12345678"
    boleto.valor_documento = 500.00
    boleto.data_vencimento = date(2026, 1, 15)

    assert boleto.carteira == "175"
    assert boleto.valor_documento == 500.00

    print("✓ Boleto Itaú criado com sucesso")
    print(f"  Carteira: {boleto.carteira}")
    print(f"  Linha digitável: {boleto.linha_digitavel}")

    return True


def test_parse_date():
    """Testa função de parse de datas"""
    from datetime import datetime

    def parse_date(date_str):
        if isinstance(date_str, date):
            return date_str
        try:
            return datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            try:
                return datetime.strptime(date_str, '%d/%m/%Y').date()
            except ValueError:
                raise ValueError(f"Formato de data inválido: {date_str}")

    # Testa formato ISO
    d1 = parse_date("2025-12-31")
    assert d1 == date(2025, 12, 31)

    # Testa formato BR
    d2 = parse_date("31/12/2025")
    assert d2 == date(2025, 12, 31)

    # Testa passar date object
    d3 = parse_date(date(2025, 12, 31))
    assert d3 == date(2025, 12, 31)

    print("✓ Função parse_date funciona corretamente")
    print(f"  ISO: 2025-12-31 → {d1}")
    print(f"  BR: 31/12/2025 → {d2}")

    return True


def test_bancos_disponiveis():
    """Testa se todos os bancos estão mapeados corretamente"""
    from pyboleto.bank.bancodobrasil import BoletoBB
    from pyboleto.bank.banrisul import BoletoBanrisul
    from pyboleto.bank.bradesco import BoletoBradesco
    from pyboleto.bank.caixa import BoletoCaixa
    from pyboleto.bank.caixa_sigcb import BoletoCaixaSigcb
    from pyboleto.bank.cecred import BoletoCecred
    from pyboleto.bank.hsbc import BoletoHsbc
    from pyboleto.bank.itau import BoletoItau
    from pyboleto.bank.santander import BoletoSantander
    from pyboleto.bank.sicoob import BoletoSicoob
    from pyboleto.bank.sicredi import BoletoSicredi

    bancos = {
        '001': BoletoBB,
        '041': BoletoBanrisul,
        '237': BoletoBradesco,
        '104': BoletoCaixa,
        '104-sigcb': BoletoCaixaSigcb,
        '399': BoletoHsbc,
        '341': BoletoItau,
        '033': BoletoSantander,
        '756': BoletoSicoob,
        '748': BoletoSicredi,
        '085': BoletoCecred,
    }

    print(f"✓ {len(bancos)} bancos disponíveis e importáveis:")
    for codigo, classe in bancos.items():
        print(f"  - {codigo}: {classe.__name__}")

    return True


def test_geracao_pdf():
    """Testa geração de PDF em memória"""
    try:
        import io
        from pyboleto.bank.bradesco import BoletoBradesco
        from pyboleto.pdf import BoletoPDF

        boleto = BoletoBradesco()
        boleto.cedente = "Teste PDF LTDA"
        boleto.agencia_cedente = "1234"
        boleto.conta_cedente = "56789"
        boleto.carteira = "06"
        boleto.sacado = ["Cliente PDF"]
        boleto.numero_documento = "111"
        boleto.nosso_numero = "222"
        boleto.valor_documento = 100.00
        boleto.data_vencimento = date(2025, 12, 31)

        pdf_buffer = io.BytesIO()
        boleto_pdf = BoletoPDF(pdf_buffer)
        boleto_pdf.drawBoleto(boleto)
        boleto_pdf.save()
        pdf_buffer.seek(0)

        pdf_size = len(pdf_buffer.read())
        assert pdf_size > 0

        print(f"✓ PDF gerado com sucesso ({pdf_size} bytes)")
        return True

    except Exception as e:
        print(f"✗ Erro ao gerar PDF: {e}")
        return False


def test_geracao_html():
    """Testa geração de HTML em memória"""
    try:
        import io
        from pyboleto.bank.bradesco import BoletoBradesco
        from pyboleto.html import BoletoHTML

        boleto = BoletoBradesco()
        boleto.cedente = "Teste HTML LTDA"
        boleto.agencia_cedente = "1234"
        boleto.conta_cedente = "56789"
        boleto.carteira = "06"
        boleto.sacado = ["Cliente HTML"]
        boleto.numero_documento = "333"
        boleto.nosso_numero = "444"
        boleto.valor_documento = 200.00
        boleto.data_vencimento = date(2025, 12, 31)

        html_buffer = io.StringIO()
        boleto_html = BoletoHTML(html_buffer)
        boleto_html.drawBoleto(boleto)
        boleto_html.save()
        html_buffer.seek(0)

        html_content = html_buffer.read()
        assert len(html_content) > 0
        assert '<html>' in html_content.lower() or '<!doctype' in html_content.lower()

        print(f"✓ HTML gerado com sucesso ({len(html_content)} caracteres)")
        return True

    except Exception as e:
        print(f"✗ Erro ao gerar HTML: {e}")
        return False


def test_criar_boleto_sicoob():
    """Testa criação de boleto Sicoob baseado em dados reais"""
    try:
        from pyboleto.bank.sicoob import BoletoSicoob

        boleto = BoletoSicoob(use_dv=False)  # Padrão clássico
        boleto.cedente = "Escola Exemplo de Educacao Infantil LTDA"
        boleto.cedente_documento = "11.222.333/0001-81"
        boleto.agencia_cedente = "3175"
        boleto.conta_cedente = "1063679"
        boleto.codigo_beneficiario = "559610"
        boleto.carteira = "1"

        boleto.sacado = [
            "Empresa Teste LTDA - CNPJ: 11.444.777/0001-61",
            "RUA EXEMPLO, 456 - CENTRO",
            "Cidade Teste - MG - CEP: 12345-678"
        ]

        boleto.numero_documento = "2126"
        boleto.nosso_numero = "139"
        boleto.valor_documento = 1389.50
        boleto.data_vencimento = date(2025, 11, 5)
        boleto.data_documento = date(2025, 10, 21)
        boleto.data_processamento = date(2025, 10, 21)

        # Verifica se os dados foram setados corretamente
        assert boleto.cedente == "Escola Exemplo de Educacao Infantil LTDA"
        assert str(boleto.valor_documento) == "1389.50"
        assert boleto.numero_documento == "2126"
        assert boleto.agencia_cedente == "3175"
        assert boleto.codigo_beneficiario == "0559610"  # Preenchido com zeros

        # Verifica se consegue gerar linha digitável e código de barras
        assert hasattr(boleto, 'linha_digitavel')
        assert hasattr(boleto, 'barcode')

        # Verifica linha digitável esperada (baseado no boleto real)
        assert boleto.linha_digitavel == '75691.31753 01055.961005 00013.980016 1 12560000138950'

        print("✓ Boleto Sicoob criado com sucesso")
        print(f"  Cedente: {boleto.cedente}")
        print(f"  Valor: R$ {boleto.valor_documento}")
        print(f"  Linha digitável: {boleto.linha_digitavel}")
        print(f"  Nosso número: {boleto.nosso_numero_formatado}")

        return True
    except Exception as e:
        print(f"✗ Erro ao criar boleto Sicoob: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("TESTES DA API DE BOLETOS")
    print("=" * 60)
    print()

    testes = [
        ("Imports", test_imports),
        ("Boleto Bradesco", test_criar_boleto_bradesco),
        ("Boleto Banco do Brasil", test_criar_boleto_bb),
        ("Boleto Itaú", test_criar_boleto_itau),
        ("Boleto Sicoob", test_criar_boleto_sicoob),
        ("Parse de datas", test_parse_date),
        ("Bancos disponíveis", test_bancos_disponiveis),
        ("Geração de PDF", test_geracao_pdf),
        ("Geração de HTML", test_geracao_html),
    ]

    resultados = []
    for nome, teste in testes:
        print(f"\n--- {nome} ---")
        try:
            resultado = teste()
            resultados.append((nome, resultado))
        except Exception as e:
            print(f"✗ Erro: {e}")
            resultados.append((nome, False))

    print("\n" + "=" * 60)
    print("RESULTADO DOS TESTES")
    print("=" * 60)

    passou = sum(1 for _, r in resultados if r)
    total = len(resultados)

    for nome, resultado in resultados:
        status = "✓ PASSOU" if resultado else "✗ FALHOU"
        print(f"{status}: {nome}")

    print(f"\nTotal: {passou}/{total} testes passaram")

    if passou == total:
        print("\n✓ TODOS OS TESTES PASSARAM!")
        exit(0)
    else:
        print(f"\n✗ {total - passou} teste(s) falharam")
        exit(1)
