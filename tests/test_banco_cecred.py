# -*- coding: utf-8 -*-
import unittest
import datetime

from pyboleto.bank.cecred import BoletoCecred

from .testutils import BoletoTestCase


class TestBancoCecred(BoletoTestCase):
    def setUp(self):
        self.dados = []
        for i in range(3):
            d = BoletoCecred()
            d.carteira = '1'
            d.agencia_cedente = '1234'
            d.conta_cedente = '123456'
            d.codigo_beneficiario = '654321'
            d.data_vencimento = datetime.date(2024, 12, 31)
            d.data_documento = datetime.date(2024, 1, 1)
            d.data_processamento = datetime.date(2024, 1, 1)
            d.valor_documento = 100.00
            d.nosso_numero = '123456789'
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
        self.assertEqual(self.dados[0].codigo_banco, '085')

    def test_codigo_dv_banco(self):
        """Testa o código do banco com DV"""
        self.assertEqual(self.dados[0].codigo_dv_banco, '085-1')

    def test_logo_image(self):
        """Testa se o logo está configurado"""
        self.assertEqual(self.dados[0].logo_image, 'logo_cecred.jpg')

    def test_especie_documento(self):
        """Testa espécie do documento padrão"""
        self.assertEqual(self.dados[0].especie_documento, 'DM')

    def test_agencia_cedente(self):
        """Testa formatação da agência"""
        self.assertEqual(self.dados[0].agencia_cedente, '1234')

    def test_conta_cedente(self):
        """Testa formatação da conta"""
        self.assertEqual(self.dados[0].conta_cedente, '123456')

    def test_codigo_beneficiario(self):
        """Testa código do beneficiário"""
        self.assertEqual(self.dados[0].codigo_beneficiario, '654321')

    def test_nosso_numero(self):
        """Testa nosso número"""
        self.assertEqual(self.dados[0].nosso_numero, '123456789')

    def test_format_nosso_numero(self):
        """Testa formatação do nosso número (conta + nosso número)"""
        # Remove caracteres não numéricos da conta e concatena com nosso número
        expected = '123456123456789'
        self.assertEqual(self.dados[0].format_nosso_numero(), expected)

    def test_campo_livre(self):
        """Testa geração do campo livre do código de barras"""
        # Formato: codigo_beneficiario(6) + conta(8) + nosso_numero(9) + carteira(2)
        # 654321 + 00123456 + 123456789 + 01
        expected = '6543210012345612345678901'
        self.assertEqual(self.dados[0].campo_livre, expected)

    def test_local_pagamento(self):
        """Testa o local de pagamento padrão"""
        expected = 'Pagável Preferencialmente nas Cooperativas do sistema Cecred. Após venc. somente na cooperativa'
        self.assertEqual(self.dados[0].local_pagamento, expected)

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


suite = unittest.TestLoader().loadTestsFromTestCase(TestBancoCecred)

if __name__ == '__main__':
    unittest.main()
