#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Gerador de Boleto Sicoob - UWBR VOX

Este script gera um boleto bancário do Sicoob baseado em boleto real.
Dados extraídos de: specs/Sicoob/Boleto_Sicoob_Real_VOX.pdf
Utiliza o padrão use_dv=False (formato clássico).
"""
import sys
import os
import datetime

# Adicionar o diretório pai ao path para importar pyboleto
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pyboleto.bank.sicoob import BoletoSicoob
from pyboleto.pdf import BoletoPDF


def gerar_boleto_vox():
    """Gera boleto para UWBR VOX - baseado em boleto real

    Dados extraídos de: specs/Sicoob/Boleto_Sicoob_Real_VOX.pdf
    Linha digitável esperada: 75691.40929 01083.446706 37487.520019 3 10770000005123
    """

    # Criar instância do boleto (padrão clássico - use_dv=False)
    boleto = BoletoSicoob(use_dv=False)

    # Dados do beneficiário (UWBR VOX)
    boleto.cedente = 'UWBR Vox Telecomunicacoes S/A'
    boleto.cedente_documento = "12.105.570/0001-25"
    boleto.cedente_endereco = (
        "Rua Juca Miranda, 349 - Jardim Sao Luiz - "
        "Montes Claros/MG - CEP: 39401-507"
    )

    # Dados bancários
    boleto.agencia_cedente = '4092'
    boleto.conta_cedente = '0'
    boleto.codigo_beneficiario = '834467'
    boleto.carteira = '1'  # Carteira simples

    # Nosso número e número do documento
    boleto.nosso_numero = '374875'
    boleto.numero_documento = '1/FAT250428093704103'

    # Datas
    boleto.data_vencimento = datetime.date(2025, 5, 10)
    boleto.data_documento = datetime.date(2025, 4, 28)
    boleto.data_processamento = datetime.date(2025, 5, 7)

    # Valor
    boleto.valor_documento = 51.23

    # Instruções
    boleto.instrucoes = [
        "Apos o vencimento cobrar 0,033 mora/dia e 2% Multa.",
        "Abril/2025",
    ]

    # Demonstrativo
    boleto.demonstrativo = [
        "Contrato: 0117917",
        "Competencia Mes: Abril",
        "Parcela Atual: 1 |Total de Parcelas: 1",
    ]

    # Dados do sacado (pagador)
    boleto.sacado = [
        "MAXWELL DA SILVA OLIVEIRA - CPF: 850.761.716-68",
        "RUA PRESIDENTE KENNEDY, 126 - PAPAVENTO",
        "Sete Lagoas - MG - CEP: 35700-483"
    ]

    return boleto


def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador de Boleto Sicoob - UWBR VOX (Boleto Real)")
    print("=" * 70)
    print()

    # Gerar boleto
    dados_boleto = gerar_boleto_vox()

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
    nome_arquivo = 'boleto_sicoob_vox.pdf'
    pdf = BoletoPDF(nome_arquivo)
    pdf.drawBoleto(dados_boleto)
    pdf.nextPage()
    pdf.save()

    print("=" * 70)
    print("Boleto gerado com sucesso:", nome_arquivo)
    print("=" * 70)


if __name__ == "__main__":
    main()
