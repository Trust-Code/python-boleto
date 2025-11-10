#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para regenerar os arquivos XML esperados dos testes do Sicoob

Este script é necessário quando você atualiza o pdftohtml (poppler-utils)
e os testes de PDF começam a falhar devido a diferenças na ordem dos
atributos XML gerados.
"""

import os
import sys
import tempfile
import subprocess
import datetime
from xml.etree.ElementTree import fromstring, tostring, indent


def pdftoxml(filename, output):
    """
    Converte PDF para XML usando pdftohtml com tratamento robusto de erros

    Args:
        filename: Caminho do arquivo PDF de entrada
        output: Caminho do arquivo XML de saída

    Returns:
        bool: True se sucesso, False se erro
    """
    # Verificar se arquivo existe
    if not os.path.exists(filename):
        print(f"❌ ERRO: Arquivo não encontrado: {filename}")
        return False

    # Verificar tamanho do arquivo
    file_size = os.path.getsize(filename)
    if file_size == 0:
        print(f"❌ ERRO: Arquivo vazio: {filename}")
        return False

    print(f"📄 Convertendo: {os.path.basename(filename)} ({file_size} bytes)")

    # Comando completo do pdftohtml
    cmd = ['pdftohtml', '-xml', '-noframes', '-i', '-q', '-stdout', filename]

    try:
        # Executar pdftohtml
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30  # Timeout de 30 segundos
        )

        # Verificar código de retorno
        if result.returncode != 0:
            print(f"❌ ERRO: pdftohtml retornou código {result.returncode}")
            if result.stderr.strip():
                print(f"   Detalhes: {result.stderr.strip()}")
            else:
                print("   Nenhum erro detalhado disponível.")
                print("   Possíveis causas:")
                print("   - PDF corrompido ou protegido por senha")
                print("   - PDF com formato não suportado")
                print("   - Permissões insuficientes")
            return False

        # Verificar se há saída
        if not result.stdout.strip():
            print("❌ ERRO: pdftohtml não gerou saída XML")
            print("   Possíveis causas:")
            print("   - PDF vazio ou sem conteúdo de texto")
            print("   - PDF protegido contra cópia")
            print("   - Formato de PDF incompatível")
            return False

        # Tentar parsear XML para validar
        try:
            root = fromstring(result.stdout)
            indent(root)  # Formatar com indentação

            # Salvar XML formatado
            with open(output, 'w', encoding='utf-8') as f:
                f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
                f.write(tostring(root, encoding='unicode'))

            # Verificar tamanho do XML gerado
            xml_size = os.path.getsize(output)
            print(f"✓ XML gerado com sucesso: {os.path.basename(output)} ({xml_size} bytes)")
            return True

        except Exception as e:
            print(f"❌ ERRO ao parsear XML: {e}")
            print("   O pdftohtml gerou XML inválido.")
            # Salvar saída bruta para debug
            debug_file = output + '.debug.txt'
            with open(debug_file, 'w', encoding='utf-8') as f:
                f.write(result.stdout)
            print(f"   Saída salva em: {debug_file}")
            return False

    except FileNotFoundError:
        print("❌ ERRO: Comando 'pdftohtml' não encontrado no sistema")
        print()
        print("   Como instalar:")
        print("   • Ubuntu/Debian: sudo apt install poppler-utils")
        print("   • Fedora/RHEL:   sudo dnf install poppler-utils")
        print("   • macOS:         brew install poppler")
        print()
        return False

    except subprocess.TimeoutExpired:
        print("❌ ERRO: Timeout ao executar pdftohtml (>30s)")
        print("   O PDF pode ser muito grande ou complexo.")
        return False

    except Exception as e:
        print(f"❌ ERRO inesperado: {type(e).__name__}: {e}")
        return False


def create_sicoob_data():
    """
    Cria dados de teste do Sicoob

    Returns:
        BoletoSicoob: Objeto com dados de teste
    """
    from pyboleto.bank.sicoob import BoletoSicoob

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


def generate_pdf(tipo='normal'):
    """
    Gera PDF de teste do Sicoob

    Args:
        tipo: 'normal' ou 'triplo'

    Returns:
        str: Caminho do arquivo PDF gerado, ou None se erro
    """
    from pyboleto.pdf import BoletoPDF

    try:
        if tipo == 'normal':
            print(f"\n📝 Gerando PDF {tipo}...")
            dados = create_sicoob_data()
            pdf_file = tempfile.mktemp(prefix="pyboleto-", suffix=".pdf")
            boleto = BoletoPDF(pdf_file, True)
            boleto.drawBoleto(dados)
            boleto.nextPage()
            boleto.save()

        elif tipo == 'triplo':
            print(f"\n📝 Gerando PDF {tipo}...")
            dados = [create_sicoob_data() for _ in range(3)]
            pdf_file = tempfile.mktemp(prefix="pyboleto-triplo-", suffix=".pdf")
            boleto = BoletoPDF(pdf_file, True)
            for d in dados:
                boleto.drawBoleto(d)
                boleto.nextPage()
            boleto.save()

        else:
            print(f"❌ ERRO: Tipo inválido: {tipo}")
            return None

        # Verificar se PDF foi criado
        if not os.path.exists(pdf_file):
            print(f"❌ ERRO: PDF não foi criado: {pdf_file}")
            return None

        file_size = os.path.getsize(pdf_file)
        if file_size == 0:
            print(f"❌ ERRO: PDF gerado está vazio: {pdf_file}")
            return None

        print(f"✓ PDF gerado: {os.path.basename(pdf_file)} ({file_size} bytes)")
        return pdf_file

    except Exception as e:
        print(f"❌ ERRO ao gerar PDF: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return None


def main():
    """Função principal do script"""

    # Banner inicial
    print("=" * 70)
    print(" Regeneração de Arquivos XML Esperados - Testes Sicoob".center(70))
    print("=" * 70)
    print()
    print("Este script regenera os arquivos XML esperados dos testes de PDF.")
    print("Necessário quando você atualiza o pdftohtml (poppler-utils).")
    print()

    # Verificar se pdftohtml está disponível
    print("🔍 Verificando dependências...")
    try:
        result = subprocess.run(
            ['pdftohtml', '-v'],
            capture_output=True,
            text=True,
            timeout=5
        )
        # pdftohtml retorna versão no stderr
        version_output = result.stderr or result.stdout
        for line in version_output.split('\n'):
            if 'version' in line.lower():
                print(f"✓ {line.strip()}")
                break
    except FileNotFoundError:
        print("❌ pdftohtml não encontrado!")
        print()
        print("Instale o poppler-utils:")
        print("  Ubuntu/Debian: sudo apt install poppler-utils")
        print("  Fedora/RHEL:   sudo dnf install poppler-utils")
        print("  macOS:         brew install poppler")
        print()
        sys.exit(1)
    except Exception as e:
        print(f"⚠ Aviso: Não foi possível verificar versão: {e}")

    print()

    # Diretório de saída
    script_dir = os.path.dirname(os.path.abspath(__file__))
    tests_xml_dir = os.path.join(script_dir, 'tests', 'xml')

    if not os.path.exists(tests_xml_dir):
        print(f"❌ ERRO: Diretório não encontrado: {tests_xml_dir}")
        sys.exit(1)

    print(f"📁 Diretório de destino: {tests_xml_dir}")
    print()

    # Contadores de sucesso/erro
    success_count = 0
    error_count = 0

    # ========== PDF NORMAL ==========
    print("-" * 70)
    print(" PDF Normal (BoletoSicoob-expected.xml)".center(70))
    print("-" * 70)

    pdf_normal = generate_pdf('normal')
    if pdf_normal:
        xml_normal = pdf_normal + '.xml'
        if pdftoxml(pdf_normal, xml_normal):
            expected_file = os.path.join(tests_xml_dir, 'BoletoSicoob-expected.xml')
            try:
                # Mover arquivo
                if os.path.exists(expected_file):
                    os.remove(expected_file)
                os.rename(xml_normal, expected_file)
                print(f"✓ Arquivo atualizado: {expected_file}")
                success_count += 1
            except Exception as e:
                print(f"❌ ERRO ao mover arquivo: {e}")
                error_count += 1
        else:
            error_count += 1

        # Limpar PDF temporário
        try:
            os.unlink(pdf_normal)
        except:
            pass
    else:
        error_count += 1

    # ========== PDF TRIPLO ==========
    print()
    print("-" * 70)
    print(" PDF Triplo (Triplo-BoletoSicoob-expected.xml)".center(70))
    print("-" * 70)

    pdf_triplo = generate_pdf('triplo')
    if pdf_triplo:
        xml_triplo = pdf_triplo + '.xml'
        if pdftoxml(pdf_triplo, xml_triplo):
            expected_file = os.path.join(tests_xml_dir, 'Triplo-BoletoSicoob-expected.xml')
            try:
                # Mover arquivo
                if os.path.exists(expected_file):
                    os.remove(expected_file)
                os.rename(xml_triplo, expected_file)
                print(f"✓ Arquivo atualizado: {expected_file}")
                success_count += 1
            except Exception as e:
                print(f"❌ ERRO ao mover arquivo: {e}")
                error_count += 1
        else:
            error_count += 1

        # Limpar PDF temporário
        try:
            os.unlink(pdf_triplo)
        except:
            pass
    else:
        error_count += 1

    # ========== RESUMO FINAL ==========
    print()
    print("=" * 70)
    print(" RESUMO".center(70))
    print("=" * 70)
    print(f"✓ Arquivos atualizados com sucesso: {success_count}")
    print(f"❌ Erros encontrados: {error_count}")
    print()

    if error_count == 0:
        print("🎉 Sucesso! Todos os arquivos foram regenerados.")
        print()
        print("Próximos passos:")
        print("  1. Execute os testes: python3 -m unittest tests.test_banco_sicoob")
        print("  2. Se passarem, faça commit dos arquivos atualizados")
        print()
        sys.exit(0)
    else:
        print("⚠ Houve erros durante a regeneração.")
        print("Verifique as mensagens acima e corrija os problemas.")
        print()
        sys.exit(1)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print()
        print()
        print("❌ Interrompido pelo usuário (Ctrl+C)")
        sys.exit(130)
    except Exception as e:
        print()
        print(f"❌ ERRO FATAL: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
