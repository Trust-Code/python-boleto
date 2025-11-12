"""
API Flask para geração de boletos bancários
Suporta todos os bancos implementados no pyboleto
"""
import io
import base64
from datetime import datetime, date
from typing import Dict, Any
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS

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
from pyboleto.pdf import BoletoPDF
from pyboleto.html import BoletoHTML

app = Flask(__name__)
CORS(app)  # Habilita CORS para permitir requisições de diferentes origens

# Mapeamento de bancos disponíveis
BANCOS_DISPONIVEIS = {
    '001': {'nome': 'Banco do Brasil', 'classe': BoletoBB},
    '041': {'nome': 'Banrisul', 'classe': BoletoBanrisul},
    '237': {'nome': 'Bradesco', 'classe': BoletoBradesco},
    '104': {'nome': 'Caixa Econômica Federal', 'classe': BoletoCaixa},
    '104-sigcb': {'nome': 'Caixa Econômica Federal SIGCB', 'classe': BoletoCaixaSigcb},
    '399': {'nome': 'HSBC', 'classe': BoletoHsbc},
    '341': {'nome': 'Itaú', 'classe': BoletoItau},
    '033': {'nome': 'Santander', 'classe': BoletoSantander},
    '756': {'nome': 'Sicoob', 'classe': BoletoSicoob},
    '748': {'nome': 'Sicredi', 'classe': BoletoSicredi},
    '085': {'nome': 'Cecred', 'classe': BoletoCecred},
}


def parse_date(date_str: str) -> date:
    """Converte string de data em objeto date"""
    if isinstance(date_str, date):
        return date_str
    try:
        return datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        try:
            return datetime.strptime(date_str, '%d/%m/%Y').date()
        except ValueError:
            raise ValueError(f"Formato de data inválido: {date_str}. Use YYYY-MM-DD ou DD/MM/YYYY")


def criar_boleto(dados: Dict[str, Any]):
    """
    Cria instância do boleto com base nos dados fornecidos
    """
    codigo_banco = dados.get('codigo_banco')

    if not codigo_banco:
        raise ValueError("Campo 'codigo_banco' é obrigatório")

    if codigo_banco not in BANCOS_DISPONIVEIS:
        raise ValueError(f"Banco {codigo_banco} não suportado")

    # Instancia a classe do banco
    BoletoClass = BANCOS_DISPONIVEIS[codigo_banco]['classe']

    # Banco do Brasil tem construtor especial
    if codigo_banco == '001':
        format_convenio = dados.get('format_convenio', 7)  # Padrão: 7 dígitos
        format_nnumero = dados.get('format_nnumero', 2)  # Padrão: formato 2
        boleto = BoletoClass(format_convenio, format_nnumero)
    else:
        boleto = BoletoClass()

    # Dados do cedente (empresa)
    boleto.cedente = dados.get('cedente', '')
    boleto.cedente_documento = dados.get('cedente_documento', '')
    boleto.cedente_endereco = dados.get('cedente_endereco', '')

    # Dados da agência e conta
    boleto.agencia_cedente = dados.get('agencia_cedente', '')
    boleto.conta_cedente = dados.get('conta_cedente', '')

    # Dados do sacado (cliente)
    # Nota: sacado pode ser uma lista de até 3 linhas
    sacado = dados.get('sacado', '')
    if isinstance(sacado, str):
        # Se for string, coloca como lista de 1 elemento
        boleto.sacado = [sacado]
    else:
        # Se já for lista, usa direto (máximo 3 linhas)
        boleto.sacado = sacado[:3] if len(sacado) > 3 else sacado

    boleto.sacado_documento = dados.get('sacado_documento', '')

    # sacado_endereco também pode ser lista de até 2 linhas
    sacado_endereco = dados.get('sacado_endereco', '')
    if sacado_endereco:
        if isinstance(sacado_endereco, str):
            boleto.sacado_endereco = [sacado_endereco]
        else:
            boleto.sacado_endereco = sacado_endereco[:2] if len(sacado_endereco) > 2 else sacado_endereco

    # Campos complementares do sacado
    if 'sacado_cidade' in dados:
        boleto.sacado_cidade = dados['sacado_cidade']
    if 'sacado_uf' in dados:
        boleto.sacado_uf = dados['sacado_uf']
    if 'sacado_cep' in dados:
        boleto.sacado_cep = dados['sacado_cep']

    # Dados do boleto
    boleto.numero_documento = dados.get('numero_documento', '')
    boleto.nosso_numero = dados.get('nosso_numero', '')
    boleto.valor_documento = float(dados.get('valor_documento', 0))

    # Datas
    if 'data_vencimento' in dados:
        boleto.data_vencimento = parse_date(dados['data_vencimento'])
    if 'data_documento' in dados:
        boleto.data_documento = parse_date(dados['data_documento'])
    if 'data_processamento' in dados:
        boleto.data_processamento = parse_date(dados['data_processamento'])

    # Campos opcionais
    if 'carteira' in dados:
        boleto.carteira = dados['carteira']
    if 'especie' in dados:
        boleto.especie = dados['especie']
    if 'especie_documento' in dados:
        boleto.especie_documento = dados['especie_documento']
    if 'aceite' in dados:
        boleto.aceite = dados['aceite']
    if 'quantidade' in dados:
        boleto.quantidade = dados['quantidade']
    if 'valor' in dados:
        boleto.valor = dados['valor']
    if 'instrucoes' in dados:
        boleto.instrucoes = dados['instrucoes']
    if 'demonstrativo' in dados:
        boleto.demonstrativo = dados['demonstrativo']
    if 'local_pagamento' in dados:
        boleto.local_pagamento = dados['local_pagamento']

    # Campos específicos por banco
    if 'convenio' in dados:
        boleto.convenio = dados['convenio']
    if 'modalidade' in dados:
        boleto.modalidade = dados['modalidade']
    if 'posto' in dados:
        boleto.posto = dados['posto']
    if 'byte_idt' in dados:
        boleto.byte_idt = dados['byte_idt']

    return boleto


def format_date(date_value) -> str:
    """Formata uma data para string, tratando tanto objetos date quanto strings"""
    if not date_value:
        return None
    if isinstance(date_value, str):
        return date_value
    if isinstance(date_value, (date, datetime)):
        return date_value.strftime('%Y-%m-%d')
    return None


def boleto_to_dict(boleto) -> Dict[str, Any]:
    """
    Converte objeto boleto em dicionário com apenas os dados calculados/modificados
    Retorna somente os campos gerados pela biblioteca, não os dados de entrada
    """
    resultado = {
        'linha_digitavel': boleto.linha_digitavel,
        'codigo_barras': boleto.barcode,
    }

    # Adiciona nosso_numero_formatado se foi formatado pelo banco
    nosso_numero_formatado = getattr(boleto, 'nosso_numero_formatado', '')
    if nosso_numero_formatado and nosso_numero_formatado != boleto.nosso_numero:
        resultado['nosso_numero_formatado'] = nosso_numero_formatado

    return resultado


@app.route('/api/health', methods=['GET'])
def health():
    """Endpoint de health check"""
    return jsonify({
        'status': 'ok',
        'message': 'API de boletos funcionando'
    })


@app.route('/api/bancos', methods=['GET'])
def listar_bancos():
    """Lista todos os bancos disponíveis"""
    bancos = [
        {
            'codigo': codigo,
            'nome': info['nome']
        }
        for codigo, info in BANCOS_DISPONIVEIS.items()
    ]
    return jsonify({
        'bancos': bancos
    })


@app.route('/api/boleto/gerar', methods=['POST'])
def gerar_boleto():
    """
    Gera boleto e retorna dados em JSON
    Opcionalmente retorna PDF ou HTML em base64
    """
    try:
        dados = request.get_json()

        if not dados:
            return jsonify({
                'erro': 'Dados não fornecidos'
            }), 400

        # Cria boleto
        boleto = criar_boleto(dados)

        # Formato de saída solicitado
        formato = dados.get('formato', 'json')  # json, pdf, html

        response = {
            'sucesso': True,
            'dados': boleto_to_dict(boleto)
        }

        # Gera PDF se solicitado
        if formato in ['pdf', 'ambos']:
            pdf_buffer = io.BytesIO()
            boleto_pdf = BoletoPDF(pdf_buffer)
            boleto_pdf.drawBoleto(boleto)
            boleto_pdf.save()
            pdf_buffer.seek(0)
            response['pdf_base64'] = base64.b64encode(pdf_buffer.read()).decode('utf-8')

        # Gera HTML se solicitado
        if formato in ['html', 'ambos']:
            html_buffer = io.StringIO()
            boleto_html = BoletoHTML(html_buffer)
            boleto_html.drawBoleto(boleto)
            boleto_html.save()
            html_buffer.seek(0)
            response['html'] = html_buffer.read()

        return jsonify(response)

    except ValueError as e:
        return jsonify({
            'erro': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'erro': f'Erro ao gerar boleto: {str(e)}'
        }), 500


@app.route('/api/boleto/pdf', methods=['POST'])
def gerar_pdf():
    """
    Gera boleto em PDF e retorna o arquivo
    """
    try:
        dados = request.get_json()

        if not dados:
            return jsonify({
                'erro': 'Dados não fornecidos'
            }), 400

        # Cria boleto
        boleto = criar_boleto(dados)

        # Gera PDF em memória
        pdf_buffer = io.BytesIO()
        boleto_pdf = BoletoPDF(pdf_buffer)
        boleto_pdf.drawBoleto(boleto)
        boleto_pdf.save()
        pdf_buffer.seek(0)

        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f'boleto_{boleto.numero_documento}.pdf'
        )

    except ValueError as e:
        return jsonify({
            'erro': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'erro': f'Erro ao gerar PDF: {str(e)}'
        }), 500


@app.route('/api/boleto/html', methods=['POST'])
def gerar_html():
    """
    Gera boleto em HTML e retorna o conteúdo
    """
    try:
        dados = request.get_json()

        if not dados:
            return jsonify({
                'erro': 'Dados não fornecidos'
            }), 400

        # Cria boleto
        boleto = criar_boleto(dados)

        # Gera HTML em memória
        html_buffer = io.StringIO()
        boleto_html = BoletoHTML(html_buffer)
        boleto_html.drawBoleto(boleto)
        boleto_html.save()
        html_buffer.seek(0)

        return html_buffer.read(), 200, {'Content-Type': 'text/html; charset=utf-8'}

    except ValueError as e:
        return jsonify({
            'erro': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'erro': f'Erro ao gerar HTML: {str(e)}'
        }), 500


@app.route('/api/boleto/gerar-multiplos', methods=['POST'])
def gerar_boletos_multiplos():
    """
    Gera múltiplos boletos em uma única requisição
    Suporta formato carnê duplo (drawBoletoCarneDuplo) ou normal (drawBoleto)

    Body:
    {
        "tipo_formato": "carne_duplo" ou "normal",
        "formato_saida": "json" ou "pdf" ou "ambos",
        "boletos": [
            { dados do boleto 1 },
            { dados do boleto 2 },
            ...
        ]
    }
    """
    try:
        dados = request.get_json()

        if not dados:
            return jsonify({
                'erro': 'Dados não fornecidos'
            }), 400

        boletos_data = dados.get('boletos', [])

        if not boletos_data:
            return jsonify({
                'erro': 'Lista de boletos não fornecida ou vazia'
            }), 400

        tipo_formato = dados.get('tipo_formato', 'normal')  # 'carne_duplo' ou 'normal'
        formato_saida = dados.get('formato_saida', 'json')  # 'json', 'pdf', 'ambos'

        # Valida tipo de formato
        if tipo_formato not in ['carne_duplo', 'normal']:
            return jsonify({
                'erro': "tipo_formato deve ser 'carne_duplo' ou 'normal'"
            }), 400

        # Valida formato carnê duplo (deve ter número par de boletos)
        if tipo_formato == 'carne_duplo' and len(boletos_data) % 2 != 0:
            return jsonify({
                'erro': f'Para formato carnê duplo, o número de boletos deve ser par. Recebido: {len(boletos_data)}'
            }), 400

        # Cria os objetos boleto
        boletos = []
        for boleto_data in boletos_data:
            boleto = criar_boleto(boleto_data)
            boletos.append(boleto)

        # Prepara resposta com dados de todos os boletos
        response = {
            'sucesso': True,
            'total_boletos': len(boletos),
            'tipo_formato': tipo_formato,
            'boletos': [boleto_to_dict(boleto) for boleto in boletos]
        }

        # Gera PDF se solicitado
        if formato_saida in ['pdf', 'ambos']:
            pdf_buffer = io.BytesIO()

            # Para carnê duplo, precisa do segundo parâmetro True
            formato_carne = (tipo_formato == 'carne_duplo')
            boleto_pdf = BoletoPDF(pdf_buffer, formato_carne)

            if tipo_formato == 'carne_duplo':
                # Formato carnê: 2 boletos por página
                for i in range(0, len(boletos), 2):
                    boleto_pdf.drawBoletoCarneDuplo(
                        boletos[i],
                        boletos[i + 1]
                    )
                    boleto_pdf.nextPage()
            else:
                # Formato normal: 1 boleto por página
                for boleto in boletos:
                    boleto_pdf.drawBoleto(boleto)
                    boleto_pdf.nextPage()

            boleto_pdf.save()
            pdf_buffer.seek(0)
            response['pdf_base64'] = base64.b64encode(pdf_buffer.read()).decode('utf-8')

        return jsonify(response)

    except ValueError as e:
        return jsonify({
            'erro': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'erro': f'Erro ao gerar boletos: {str(e)}'
        }), 500


@app.route('/api/boleto/pdf-multiplos', methods=['POST'])
def gerar_pdf_multiplos():
    """
    Gera múltiplos boletos em PDF e retorna o arquivo para download
    Suporta formato carnê duplo (drawBoletoCarneDuplo) ou normal (drawBoleto)

    Body:
    {
        "tipo_formato": "carne_duplo" ou "normal",
        "boletos": [
            { dados do boleto 1 },
            { dados do boleto 2 },
            ...
        ]
    }
    """
    try:
        dados = request.get_json()

        if not dados:
            return jsonify({
                'erro': 'Dados não fornecidos'
            }), 400

        boletos_data = dados.get('boletos', [])

        if not boletos_data:
            return jsonify({
                'erro': 'Lista de boletos não fornecida ou vazia'
            }), 400

        tipo_formato = dados.get('tipo_formato', 'normal')  # 'carne_duplo' ou 'normal'

        # Valida tipo de formato
        if tipo_formato not in ['carne_duplo', 'normal']:
            return jsonify({
                'erro': "tipo_formato deve ser 'carne_duplo' ou 'normal'"
            }), 400

        # Valida formato carnê duplo (deve ter número par de boletos)
        if tipo_formato == 'carne_duplo' and len(boletos_data) % 2 != 0:
            return jsonify({
                'erro': f'Para formato carnê duplo, o número de boletos deve ser par. Recebido: {len(boletos_data)}'
            }), 400

        # Cria os objetos boleto
        boletos = []
        for boleto_data in boletos_data:
            boleto = criar_boleto(boleto_data)
            boletos.append(boleto)

        # Gera PDF em memória
        pdf_buffer = io.BytesIO()

        # Para carnê duplo, precisa do segundo parâmetro True
        formato_carne = (tipo_formato == 'carne_duplo')
        boleto_pdf = BoletoPDF(pdf_buffer, formato_carne)

        if tipo_formato == 'carne_duplo':
            # Formato carnê: 2 boletos por página
            for i in range(0, len(boletos), 2):
                boleto_pdf.drawBoletoCarneDuplo(
                    boletos[i],
                    boletos[i + 1]
                )
                boleto_pdf.nextPage()
        else:
            # Formato normal: 1 boleto por página
            for boleto in boletos:
                boleto_pdf.drawBoleto(boleto)
                boleto_pdf.nextPage()

        boleto_pdf.save()
        pdf_buffer.seek(0)

        # Define nome do arquivo
        if tipo_formato == 'carne_duplo':
            filename = f'carne_duplo_{len(boletos)}_parcelas.pdf'
        else:
            filename = f'boletos_multiplos_{len(boletos)}.pdf'

        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )

    except ValueError as e:
        return jsonify({
            'erro': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'erro': f'Erro ao gerar PDF de múltiplos boletos: {str(e)}'
        }), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'erro': 'Endpoint não encontrado'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'erro': 'Erro interno do servidor'
    }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
