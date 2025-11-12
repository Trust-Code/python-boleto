#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Gerador de Boleto Sicoob - ESCOLA SKIPPER'S

Este script gera um boleto bancário do Sicoob baseado em boleto real.
Dados extraídos de: specs/Sicoob/Boleto_Sicoob_Real_SKIPPERs.pdf
Utiliza o padrão use_dv=False (formato clássico).
"""
import sys
import os
import datetime

# Adicionar o diretório pai ao path para importar pyboleto
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pyboleto.bank.sicoob import BoletoSicoob
from pyboleto.pdf import BoletoPDF


def gerar_boleto_skippers():
    """Gera boleto para SKIPPERS - baseado em boleto real

    Dados extraídos de: specs/Sicoob/Boleto_Sicoob_Real_SKIPPERs.pdf
    Linha digitável esperada: 75691.31753 01055.961005 00013.980016 1 12560000138950
    """

    # Criar instância do boleto (padrão clássico - use_dv=False)
    boleto = BoletoSicoob(use_dv=False)

    # Dados do beneficiário (ESCOLA SKIPPER'S)
    boleto.cedente = "Escola Exemplo de Educacao Infantil LTDA"
    boleto.cedente_documento = "11.222.333/0001-81"
    boleto.cedente_endereco = (
        "Rua das Escolas, 100 - Centro - "
        "Cidade Teste/MG - CEP: 12345-678"
    )

    # Dados bancários
    boleto.agencia_cedente = '3175'
    boleto.conta_cedente = '1063679'
    boleto.codigo_beneficiario = '559610'
    boleto.carteira = '1'  # Carteira simples

    # Nosso número e número do documento
    boleto.nosso_numero = '139'
    boleto.numero_documento = '2126'

    # Datas
    boleto.data_vencimento = datetime.date(2025, 11, 5)
    boleto.data_documento = datetime.date(2025, 10, 21)
    boleto.data_processamento = datetime.date(2025, 10, 21)

    # Valor
    boleto.valor_documento = 1389.50

    # Instruções
    boleto.instrucoes = [
        "Mensalidade - 2 Periodo B - 11a",
        "Aluno Teste",
        "DESCONTO DE R$ 69,48 ATE 05/11/2025",
        "APOS VENCIMENTO MULTA DE R$ 27,79",
        "APOS VENCIMENTO JUROS DE R$ 0,48 AO DIA",
    ]

    # Demonstrativo
    boleto.demonstrativo = [
        "Mensalidade - 2 Periodo B - 11a",
        "Aluno Teste",
    ]

    # Dados do sacado (pagador)
    boleto.sacado = [
        "Empresa Teste LTDA - CNPJ: 11.444.777/0001-61",
        "RUA EXEMPLO, 456 - CENTRO",
        "Cidade Teste - MG - CEP: 12345-678"
    ]

    return boleto


def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador de Boleto Sicoob - ESCOLA SKIPPER'S (Boleto Real)")
    print("=" * 70)
    print()

    # Gerar boleto
    dados_boleto = gerar_boleto_skippers()

    # Mostrar informações
    print("Beneficiário:", dados_boleto.cedente)
    print("Agência/Conta:", dados_boleto.agencia_cedente, "/",
          dados_boleto.codigo_beneficiario)
    print("Nosso Número:", dados_boleto.nosso_numero_formatado)
    print("Vencimento:", dados_boleto.data_vencimento.strftime("%d/%m/%Y"))
    print("Valor: R$", dados_boleto.valor_documento)
    print()
    print("Linha Digitável:", dados_boleto.linha_digitavel)
    print("Código de Barras:", dados_boleto.barcode)
    print()

    # Gerar PDF
    nome_arquivo = 'boleto_sicoob_skippers.pdf'
    pdf = BoletoPDF(nome_arquivo)
    pdf.drawBoleto(dados_boleto)
    pdf.nextPage()
    pdf.save()

    print("=" * 70)
    print("Boleto gerado com sucesso:", nome_arquivo)
    print("=" * 70)


if __name__ == "__main__":
    main()
