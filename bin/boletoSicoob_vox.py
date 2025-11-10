#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Gerador de Boleto Sicoob - VOX TELECOM

Este script gera um boleto bancário do Sicoob para a empresa VOX TELECOM.
Utiliza o padrão use_dv=True (formato 2025+).
"""
import sys
import os
import datetime

# Adicionar o diretório pai ao path para importar pyboleto
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pyboleto.bank.sicoob import BoletoSicoob
from pyboleto.pdf import BoletoPDF


def gerar_boleto_vox():
    """Gera boleto para VOX TELECOM"""

    # Criar instância do boleto (padrão 2025+ - use_dv=True)
    boleto = BoletoSicoob(use_dv=True)

    # Dados do beneficiário (VOX TELECOM)
    boleto.cedente = 'VOX TELECOM SERVICOS LTDA'
    boleto.cedente_documento = "23.456.789/0001-45"
    boleto.cedente_endereco = (
        "Rua das Comunicações, 250 - Belo Horizonte/MG - CEP: 30120-000"
    )

    # Dados bancários
    boleto.agencia_cedente = '3069'
    boleto.conta_cedente = '84725'
    boleto.codigo_beneficiario = '225'
    boleto.carteira = '1'  # Carteira simples

    # Nosso número e número do documento
    boleto.nosso_numero = '1250'
    boleto.numero_documento = 'FAT-2025/0315'

    # Datas (período 2)
    boleto.data_vencimento = datetime.date(2025, 6, 15)
    boleto.data_documento = datetime.date(2025, 5, 15)
    boleto.data_processamento = datetime.date(2025, 5, 15)

    # Valor
    boleto.valor_documento = 189.90

    # Instruções
    boleto.instrucoes = [
        "- Não receber após 30 dias do vencimento",
        "- Multa de 2% após o vencimento",
        "- Juros de mora de 1% ao mês",
        "- Em caso de dúvidas ligue: (31) 3333-4444",
    ]

    # Demonstrativo
    boleto.demonstrativo = [
        "- Plano Internet Fibra 200MB - R$ 149,90",
        "- TV por assinatura HD - R$ 40,00",
        "- Total: R$ 189,90",
        "- Referência: 05/2025",
    ]

    # Dados do sacado (pagador)
    boleto.sacado = [
        "Maria Oliveira Santos",
        "Rua das Flores, 456 - Apto 301 - Savassi - Belo Horizonte/MG",
        "CPF: 123.456.789-00"
    ]

    return boleto


def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador de Boleto Sicoob - VOX TELECOM")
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
