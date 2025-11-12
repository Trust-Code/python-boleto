#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para decodificar PDF em Base64 retornado pela API
Uso: python decode_pdf_base64.py <base64_string> [output.pdf]
"""

import base64
import sys
import json

def decode_pdf_from_base64(base64_string, output_file="boleto.pdf"):
    """
    Decodifica uma string Base64 e salva como arquivo PDF

    Args:
        base64_string (str): String Base64 do PDF
        output_file (str): Nome do arquivo de saída

    Returns:
        bool: True se sucesso, False se erro
    """
    try:
        # Remove espaços e quebras de linha
        base64_string = base64_string.strip().replace('\n', '').replace('\r', '')

        # Decodifica Base64
        pdf_bytes = base64.b64decode(base64_string)

        # Salva arquivo
        with open(output_file, 'wb') as f:
            f.write(pdf_bytes)

        print(f"✅ PDF salvo com sucesso: {output_file}")
        print(f"📊 Tamanho: {len(pdf_bytes)} bytes")
        return True

    except Exception as e:
        print(f"❌ Erro ao decodificar PDF: {e}")
        return False

def decode_from_json_response(json_file, output_file="boleto.pdf"):
    """
    Extrai e decodifica PDF de uma resposta JSON da API

    Args:
        json_file (str): Caminho para arquivo JSON com resposta da API
        output_file (str): Nome do arquivo PDF de saída

    Returns:
        bool: True se sucesso, False se erro
    """
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Procura campo pdf_base64
        if 'pdf_base64' in data:
            base64_string = data['pdf_base64']
        elif 'dados' in data and 'pdf_base64' in data['dados']:
            base64_string = data['dados']['pdf_base64']
        else:
            print("❌ Campo 'pdf_base64' não encontrado no JSON")
            return False

        print(f"📄 Base64 encontrado no JSON ({len(base64_string)} caracteres)")
        return decode_pdf_from_base64(base64_string, output_file)

    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {json_file}")
        return False
    except json.JSONDecodeError:
        print(f"❌ Erro ao ler JSON: arquivo inválido")
        return False
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def print_usage():
    """Imprime instruções de uso"""
    print("="*60)
    print("🔓 DECODIFICADOR DE PDF BASE64")
    print("="*60)
    print("\nUso:")
    print("  1. Decodificar string Base64 direta:")
    print("     python decode_pdf_base64.py <base64_string> [output.pdf]")
    print()
    print("  2. Extrair de arquivo JSON:")
    print("     python decode_pdf_base64.py --json <response.json> [output.pdf]")
    print()
    print("Exemplos:")
    print("  python decode_pdf_base64.py JVBERi0xLjQK... boleto.pdf")
    print("  python decode_pdf_base64.py --json response.json boleto.pdf")
    print()

def main():
    """Função principal"""
    if len(sys.argv) < 2:
        print_usage()
        return

    # Modo JSON
    if sys.argv[1] == "--json":
        if len(sys.argv) < 3:
            print("❌ Erro: Especifique o arquivo JSON")
            print_usage()
            return

        json_file = sys.argv[2]
        output_file = sys.argv[3] if len(sys.argv) > 3 else "boleto.pdf"

        print(f"📁 Lendo JSON: {json_file}")
        decode_from_json_response(json_file, output_file)
        return

    # Modo Base64 direto
    base64_string = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "boleto.pdf"

    print(f"🔓 Decodificando Base64 ({len(base64_string)} caracteres)...")
    decode_pdf_from_base64(base64_string, output_file)

if __name__ == "__main__":
    main()
