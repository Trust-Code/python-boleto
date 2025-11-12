# -*- coding: utf-8 -*-
from datetime import date
from pyboleto.data import BoletoData, CustomProperty


class BoletoSicoob(BoletoData):
    '''Implementa Boleto Sicoob

        Gera Dados necessários para criação de boleto para o banco Sicoob
    '''

    agencia_cedente = CustomProperty('agencia_cedente', 4)
    conta_cedente = CustomProperty('conta_cedente', 6)
    codigo_beneficiario = CustomProperty('codigo_beneficiario', 7)
    nosso_numero = CustomProperty('nosso_numero', 7)

    carteira = CustomProperty('carteira', 1)

    def __init__(self, use_dv=False):
        super(BoletoSicoob, self).__init__()
        self.use_dv = use_dv  # False para compatibilidade com mudanças 2025 (DV opcional)

        self.codigo_banco = "756"
        self.logo_image = "logo_sicoob.jpg"
        self.especie_documento = 'DM'
        self.label_cedente = 'Coop Contr/Cód Beneficiário'
        self.local_pagamento = 'Pagável Preferencialmente nas Cooperativas ' +\
            'da Rede Sicoob ou Qualquer Banco até o Vencimento.'

        # Evita KeyError no template HTML
        if not hasattr(self, "valor_desconto"):
            self.valor_desconto = "0,00"

    @property
    def modalidade(self):
        # Sicoob tem dois padrões:
        # - use_dv=True (padrão 2025+): sempre '03'
        # - use_dv=False (padrão anterior): '01' se carteira='1', '03' se carteira='3'
        if self.use_dv:
            return '03'
        else:
            return '01' if self.carteira == '1' else '03'

    @property
    def dv_nosso_numero(self):
        # DV sempre é calculado para o campo livre do código de barras
        # Usa nosso_numero sem o espaço para o cálculo do DV
        nn_sem_espaco = self.nosso_numero.zfill(7)
        composto = "%4s%10s%7s" % (self.agencia_cedente.zfill(4),
                                   self.codigo_beneficiario.zfill(10),
                                   nn_sem_espaco)
        constante = '319731973197319731973'
        soma = 0
        for i in range(21):
            soma += int(composto[i]) * int(constante[i])
        resto = soma % 11
        # Retorna inteiro para compatibilidade com testes
        dv = 0 if (resto == 1 or resto == 0) else (11 - resto)
        return dv

    @property
    def agencia_conta_cedente(self):
        return "%s/%s" % (self.agencia_cedente, self.codigo_beneficiario)

    def format_nosso_numero(self):
        # Formata apenas o número base (sem DV)
        if self.use_dv:
            return ' ' + self.nosso_numero.zfill(7)  # Formato 2025+: espaço inicial + zeros
        else:
            return self.nosso_numero.lstrip('0') or '0'  # Formato padrão: sem espaço, sem zeros à esquerda

    @property
    def nosso_numero_formatado(self):
        # Sempre inclui o DV na formatação
        nn = self.format_nosso_numero()
        dv = self.dv_nosso_numero
        return "%s-%s" % (nn, str(dv))

    @property
    def codigo_dv_banco(self):
        return '756-0'

    @property
    def fator_vencimento(self):
        if not self.data_vencimento:
            return '0000'  # Sem vencimento, conforme PDF
        if self.data_vencimento < date(2025, 2, 22):
            return (self.data_vencimento - date(1997, 10, 7)).days
        else:
            return (self.data_vencimento - date(2025, 2, 22)).days + 1000

    @property
    def campo_livre(self):
        # Nosso número sempre é 7 dígitos + 1 DV = 8 dígitos no campo livre
        nn = self.nosso_numero.zfill(7)
        dv = str(self.dv_nosso_numero)
        nn_completo = nn + dv
        # Primeiro dígito do campo livre depende do padrão:
        # - use_dv=True (padrão 2025+): sempre '3'
        # - use_dv=False (padrão anterior): usa valor da carteira ('1' ou '3')
        primeiro_digito = '3' if self.use_dv else self.carteira
        content = "%1s%4s%2s%7s%8s%3s" % (primeiro_digito,
                                          self.agencia_cedente.zfill(4),
                                          self.modalidade.zfill(2),
                                          self.codigo_beneficiario.zfill(7),
                                          nn_completo,
                                          '001')
        return content
