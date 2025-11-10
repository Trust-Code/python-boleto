#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Gerador de Boleto Sicoob - SKIPPERS LTDA

Este script gera um boleto bancário do Sicoob para a empresa SKIPPERS LTDA.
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
    """Gera boleto para SKIPPERS LTDA"""

    # Criar instância do boleto (padrão clássico - use_dv=False)
    boleto = BoletoSicoob(use_dv=False)

    # Dados do beneficiário (SKIPPERS LTDA)
    boleto.cedente = 'SKIPPERS TRANSPORTES LTDA'
    boleto.cedente_documento = "12.345.678/0001-90"
    boleto.cedente_endereco = (
        "Av. Principal, 1500 - Distrito Industrial - "
        "São Paulo/SP - CEP: 01234-567"
    )

    # Dados bancários
    boleto.agencia_cedente = '4092'
    boleto.conta_cedente = '123456'
    boleto.codigo_beneficiario = '834467'
    boleto.carteira = '1'  # Carteira simples

    # Nosso número e número do documento
    boleto.nosso_numero = '374875'
    boleto.numero_documento = '2025/001'

    # Datas
    boleto.data_vencimento = datetime.date(2025, 5, 10)
    boleto.data_documento = datetime.date(2025, 4, 10)
    boleto.data_processamento = datetime.date(2025, 4, 10)

    # Valor
    boleto.valor_documento = 51.23

    # Instruções
    boleto.instrucoes = [
        "- Não receber após o vencimento",
        "- Multa de 2% após o vencimento",
        "- Juros de 0,033% ao dia",
    ]

    # Demonstrativo
    boleto.demonstrativo = [
        "- Serviço de transporte - Nota Fiscal 12345",
        "- Referente ao mês 04/2025",
        "- Total: R$ 51,23",
    ]

    # Dados do sacado (pagador)
    boleto.sacado = [
        "João da Silva Transportes ME",
        "Rua Comercial, 789 - Centro - São Paulo/SP",
        "CNPJ: 98.765.432/0001-10"
    ]

    return boleto


def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador de Boleto Sicoob - SKIPPERS LTDA")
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
