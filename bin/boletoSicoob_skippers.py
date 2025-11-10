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
    boleto.cedente = "ESCOLA SKIPPER'S BILINGUE DE EDUCACAO INFANTIL E E"
    boleto.cedente_documento = "35.313.823/0001-51"
    boleto.cedente_endereco = (
        "POLICENAS MASCARENHAS 355 - SAO GERALDO - "
        "Sete Lagoas/MG - CEP: 35700-184"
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
        "ALICE FERREIRA CRUZ E OLIVEIRA",
        "DESCONTO DE R$ 69,48 ATE 05/11/2025",
        "APOS VENCIMENTO MULTA DE R$ 27,79",
        "APOS VENCIMENTO JUROS DE R$ 0,48 AO DIA",
    ]

    # Demonstrativo
    boleto.demonstrativo = [
        "Mensalidade - 2 Periodo B - 11a",
        "ALICE FERREIRA CRUZ E OLIVEIRA",
    ]

    # Dados do sacado (pagador)
    boleto.sacado = [
        "M&S DO BRASIL LTDA - CNPJ: 05.230.380/0001-74",
        "RUA PROFESSOR MARCIANO TAO 399 - SANTA LUZIA",
        "SETE LAGOAS - MG - CEP: 35700-063"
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
