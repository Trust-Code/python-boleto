#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Script para regenerar os arquivos XML esperados dos testes do Sicoob"""

import os
import tempfile
import subprocess
import datetime
from pyboleto.pdf import BoletoPDF
from pyboleto.bank.sicoob import BoletoSicoob

def create_sicoob_data():
    """Cria dados de teste do Sicoob"""
    d = BoletoSicoob(use_dv=True)
    d.carteira = '1'
    d.agencia_cedente = '3069'
    d.conta_cedente = '84725'
    d.codigo_beneficiario = '225'
    d.data_vencimento = datetime.date(2016, 5, 6)
    d.data_documento = datetime.date(2016, 4, 8)
    d.data_processamento = datetime.date(2016, 4, 8)
    d.valor_documento = 97.50
    d.nosso_numero = '3'
    d.numero_documento = '1212/1'
    return d

def generate_pdf_normal():
    """Gera PDF normal do Sicoob"""
    print("Gerando PDF normal...")
    dados = create_sicoob_data()

    pdf_file = tempfile.mktemp(prefix="pyboleto-", suffix=".pdf")
    boleto = BoletoPDF(pdf_file, True)
    boleto.drawBoleto(dados)
    boleto.nextPage()
    boleto.save()

    print(f"PDF gerado: {pdf_file}")
    return pdf_file

def generate_pdf_triplo():
    """Gera PDF triplo do Sicoob"""
    print("Gerando PDF triplo...")
    dados = [create_sicoob_data() for _ in range(3)]

    pdf_file = tempfile.mktemp(prefix="pyboleto-triplo-", suffix=".pdf")
    boleto = BoletoPDF(pdf_file, True)
    for d in dados:
        boleto.drawBoleto(d)
        boleto.nextPage()
    boleto.save()

    print(f"PDF triplo gerado: {pdf_file}")
    return pdf_file

def convert_pdf_to_xml(pdf_file):
    """Converte PDF para XML usando pdftohtml"""
    xml_file = pdf_file + '.xml'
    print(f"Convertendo {pdf_file} para XML...")

    try:
        subprocess.run(
            ['pdftohtml', '-xml', '-stdout', pdf_file],
            check=True,
            capture_output=True,
            text=True,
            stdout=open(xml_file, 'w')
        )
        print(f"XML gerado: {xml_file}")
        return xml_file
    except FileNotFoundError:
        print("ERRO: pdftohtml não encontrado. Instale com: sudo apt install poppler-utils")
        return None
    except subprocess.CalledProcessError as e:
        print(f"ERRO ao converter PDF: {e}")
        return None

def main():
    """Função principal"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    tests_xml_dir = os.path.join(script_dir, 'tests', 'xml')

    print("="*60)
    print("Regenerando arquivos XML esperados para testes do Sicoob")
    print("="*60)
    print()

    # Gerar PDF normal
    pdf_normal = generate_pdf_normal()
    xml_normal = convert_pdf_to_xml(pdf_normal)

    if xml_normal:
        expected_file = os.path.join(tests_xml_dir, 'BoletoSicoob-expected.xml')
        os.rename(xml_normal, expected_file)
        print(f"✓ Arquivo atualizado: {expected_file}")
        os.unlink(pdf_normal)

    print()

    # Gerar PDF triplo
    pdf_triplo = generate_pdf_triplo()
    xml_triplo = convert_pdf_to_xml(pdf_triplo)

    if xml_triplo:
        expected_file = os.path.join(tests_xml_dir, 'Triplo-BoletoSicoob-expected.xml')
        os.rename(xml_triplo, expected_file)
        print(f"✓ Arquivo atualizado: {expected_file}")
        os.unlink(pdf_triplo)

    print()
    print("="*60)
    print("Concluído! Execute os testes para verificar:")
    print("  python3 -m unittest tests.test_banco_sicoob")
    print("="*60)

if __name__ == '__main__':
    main()
