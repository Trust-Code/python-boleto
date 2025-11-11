# -*- coding: utf-8 -*-
import unittest
import datetime

from pyboleto.bank.caixa_sigcb import BoletoCaixaSigcb

from .testutils import BoletoTestCase


class TestBancoCaixaSigcb(BoletoTestCase):
    def setUp(self):
        self.dados = []
        for i in range(3):
            d = BoletoCaixaSigcb()
            d.agencia_cedente = '1234'
            d.conta_cedente = '123456-7'
            # Nosso número tem 17 dígitos no formato específico da Caixa SIGCB
            # Posições: 0-1: modalidade, 2-4: primeira parte, 5-7: segunda parte, 8-16: terceira parte
            d.nosso_numero = '14123456789012345'
            d.data_vencimento = datetime.date(2024, 12, 31)
            d.data_documento = datetime.date(2024, 1, 1)
            d.data_processamento = datetime.date(2024, 1, 1)
            d.valor_documento = 250.00
            d.numero_documento = '12345'
            d.cedente = 'Empresa Teste LTDA'
            d.cedente_documento = '000.000.001-91'
            d.sacado = [
                'Cliente Teste 1',
                'Rua Exemplo, 123 - Centro',
                'Cidade Teste - UF - CEP: 12345-678'
            ]
            self.dados.append(d)

    def test_codigo_banco(self):
        """Testa se o código do banco está correto"""
        self.assertEqual(self.dados[0].codigo_banco, '104')

    def test_logo_image(self):
        """Testa se o logo está configurado"""
        self.assertEqual(self.dados[0].logo_image, 'logo_bancocaixa.jpg')

    def test_local_pagamento(self):
        """Testa o local de pagamento padrão"""
        expected = 'Preferencialmente nas Casas Lotéricas e Agências da Caixa'
        self.assertEqual(self.dados[0].local_pagamento, expected)

    def test_agencia_cedente(self):
        """Testa formatação da agência"""
        self.assertEqual(self.dados[0].agencia_cedente, '1234')

    def test_conta_cedente(self):
        """Testa conta do cedente"""
        self.assertEqual(self.dados[0].conta_cedente, '123456-7')

    def test_nosso_numero(self):
        """Testa nosso número (17 dígitos)"""
        self.assertEqual(self.dados[0].nosso_numero, '14123456789012345')
        self.assertEqual(len(self.dados[0].nosso_numero), 17)

    def test_format_nosso_numero(self):
        """Testa formatação do nosso número"""
        # Para Caixa SIGCB, o nosso número formatado é o próprio nosso número
        self.assertEqual(
            self.dados[0].format_nosso_numero(),
            '14123456789012345'
        )

    def test_nosso_numero_formatado(self):
        """Testa propriedade nosso_numero_formatado"""
        self.assertEqual(
            self.dados[0].nosso_numero_formatado,
            '14123456789012345'
        )

    def test_campo_livre_estrutura(self):
        """Testa estrutura do campo livre (25 dígitos)"""
        campo = self.dados[0].campo_livre
        # Campo livre deve ter 25 dígitos (24 + 1 DV)
        self.assertEqual(len(campo), 25)

        # Verifica que é numérico
        self.assertTrue(campo.isdigit())

    def test_campo_livre_composicao(self):
        """Testa composição do campo livre"""
        # Conta sem DV: 123456
        # DV da conta (módulo 11): calculado
        # Nosso número partes:
        #   - posições 2-4: 123
        #   - posição 0: 1
        #   - posições 5-7: 456
        #   - posição 1: 4
        #   - posições 8-16: 789012345

        campo = self.dados[0].campo_livre

        # Primeiros 6 dígitos: conta sem DV
        conta_parte = campo[0:6]
        self.assertEqual(conta_parte, '123456')

        # Verifica que campo livre tem exatamente 25 caracteres
        self.assertEqual(len(campo), 25)

    def test_linha_digitavel_gerada(self):
        """Testa se a linha digitável é gerada sem erros"""
        # Apenas verifica se não gera exceção e retorna string
        linha = self.dados[0].linha_digitavel
        self.assertIsInstance(linha, str)
        self.assertTrue(len(linha) > 0)

    def test_barcode_gerado(self):
        """Testa se o código de barras é gerado sem erros"""
        # Apenas verifica se não gera exceção e retorna string
        barcode = self.dados[0].barcode
        self.assertIsInstance(barcode, str)
        self.assertEqual(len(barcode), 44)  # Código de barras tem 44 dígitos

    def test_barcode_estrutura(self):
        """Testa estrutura básica do código de barras"""
        barcode = self.dados[0].barcode

        # Primeiros 3 dígitos: código do banco
        self.assertEqual(barcode[0:3], '104')

        # 4º dígito: código da moeda (9 para Real)
        self.assertEqual(barcode[3], '9')


suite = unittest.TestLoader().loadTestsFromTestCase(TestBancoCaixaSigcb)

if __name__ == '__main__':
    unittest.main()
