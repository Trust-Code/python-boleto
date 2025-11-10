# -*- coding: utf-8 -*-
import unittest
import datetime

from pyboleto.bank.sicoob import BoletoSicoob

from .testutils import BoletoTestCase


class TestBancoSicoob(BoletoTestCase):
    def setUp(self):
        self.dados = []
        for i in range(3):
            d = BoletoSicoob(use_dv=True)  # Habilita DV para testes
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
            self.dados.append(d)

    def test_linha_digitavel(self):
        self.assertEqual(
            self.dados[0].linha_digitavel,
            '75693.30694 03000.022503 00000.350017 3 67860000009750'
        )

    def test_agencia(self):
        self.assertEqual(self.dados[0].agencia_cedente, '3069')

    def test_conta(self):
        self.assertEqual(self.dados[0].conta_cedente, '84725'.zfill(6))

    def test_dv_nosso_numero(self):
        self.assertEqual(self.dados[0].dv_nosso_numero, 5)


class TestBancoSicoobSkippers(BoletoTestCase):
    """Testes para boleto real - SKIPPERS LTDA (padrão clássico use_dv=False)"""

    def setUp(self):
        # Boleto SKIPPERS - padrão clássico (use_dv=False)
        d = BoletoSicoob(use_dv=False)
        d.cedente = 'SKIPPERS TRANSPORTES LTDA'
        d.cedente_documento = "12.345.678/0001-90"
        d.agencia_cedente = '4092'
        d.conta_cedente = '123456'
        d.codigo_beneficiario = '834467'
        d.carteira = '1'
        d.nosso_numero = '374875'
        d.numero_documento = '2025/001'
        d.data_vencimento = datetime.date(2025, 5, 10)
        d.data_documento = datetime.date(2025, 4, 10)
        d.data_processamento = datetime.date(2025, 4, 10)
        d.valor_documento = 51.23
        d.sacado = [
            "João da Silva Transportes ME",
            "Rua Comercial, 789 - Centro - São Paulo/SP",
            "CNPJ: 98.765.432/0001-10"
        ]

        self.dados = [d]

    def test_linha_digitavel_skippers(self):
        """Testa linha digitável do boleto SKIPPERS"""
        # Linha esperada para padrão clássico (use_dv=False)
        self.assertEqual(
            self.dados[0].linha_digitavel,
            '75691.40929 01083.446706 37487.520019 3 10770000005123'
        )

    def test_nosso_numero_formatado_skippers(self):
        """Testa formatação do nosso número SKIPPERS"""
        # Padrão clássico: sem espaço, sem zeros à esquerda
        self.assertEqual(self.dados[0].nosso_numero_formatado, '374875-2')

    def test_campo_livre_skippers(self):
        """Testa campo livre do boleto SKIPPERS"""
        # Primeiro dígito '1' (carteira), modalidade '01'
        self.assertEqual(
            self.dados[0].campo_livre,
            '1409201083446703748752001'
        )

    def test_agencia_skippers(self):
        """Testa agência SKIPPERS"""
        self.assertEqual(self.dados[0].agencia_cedente, '4092')

    def test_codigo_beneficiario_skippers(self):
        """Testa código beneficiário SKIPPERS"""
        self.assertEqual(self.dados[0].codigo_beneficiario, '0834467')

    def test_dv_nosso_numero_skippers(self):
        """Testa DV do nosso número SKIPPERS"""
        self.assertEqual(self.dados[0].dv_nosso_numero, 2)

    def test_modalidade_skippers(self):
        """Testa modalidade SKIPPERS (padrão clássico)"""
        # use_dv=False + carteira='1' = modalidade '01'
        self.assertEqual(self.dados[0].modalidade, '01')


class TestBancoSicoobVox(BoletoTestCase):
    """Testes para boleto real - VOX TELECOM (padrão 2025+ use_dv=True)"""

    def setUp(self):
        # Boleto VOX - padrão 2025+ (use_dv=True)
        d = BoletoSicoob(use_dv=True)
        d.cedente = 'VOX TELECOM SERVICOS LTDA'
        d.cedente_documento = "23.456.789/0001-45"
        d.agencia_cedente = '3069'
        d.conta_cedente = '84725'
        d.codigo_beneficiario = '225'
        d.carteira = '1'
        d.nosso_numero = '1250'
        d.numero_documento = 'FAT-2025/0315'
        d.data_vencimento = datetime.date(2025, 6, 15)
        d.data_documento = datetime.date(2025, 5, 15)
        d.data_processamento = datetime.date(2025, 5, 15)
        d.valor_documento = 189.90
        d.sacado = [
            "Maria Oliveira Santos",
            "Rua das Flores, 456 - Apto 301 - Savassi - Belo Horizonte/MG",
            "CPF: 123.456.789-00"
        ]

        self.dados = [d]

    def test_linha_digitavel_vox(self):
        """Testa linha digitável do boleto VOX"""
        # Linha esperada para padrão 2025+ (use_dv=True)
        self.assertEqual(
            self.dados[0].linha_digitavel,
            '75693.30694 03000.022503 00125.040014 1 11130000018990'
        )

    def test_nosso_numero_formatado_vox(self):
        """Testa formatação do nosso número VOX"""
        # Padrão 2025+: com espaço inicial e zeros
        self.assertEqual(self.dados[0].nosso_numero_formatado, ' 0001250-4')

    def test_campo_livre_vox(self):
        """Testa campo livre do boleto VOX"""
        # Primeiro dígito '3' (padrão 2025+), modalidade '03'
        self.assertEqual(
            self.dados[0].campo_livre,
            '3306903000022500012504001'
        )

    def test_agencia_vox(self):
        """Testa agência VOX"""
        self.assertEqual(self.dados[0].agencia_cedente, '3069')

    def test_codigo_beneficiario_vox(self):
        """Testa código beneficiário VOX"""
        self.assertEqual(self.dados[0].codigo_beneficiario, '0000225')

    def test_dv_nosso_numero_vox(self):
        """Testa DV do nosso número VOX"""
        self.assertEqual(self.dados[0].dv_nosso_numero, 4)

    def test_modalidade_vox(self):
        """Testa modalidade VOX (padrão 2025+)"""
        # use_dv=True = sempre modalidade '03'
        self.assertEqual(self.dados[0].modalidade, '03')

    def test_fator_vencimento_periodo2_vox(self):
        """Testa fator de vencimento no período 2 (pós 22/02/2025)"""
        # Data 15/06/2025 = 113 dias após 22/02/2025 + 1000 = 1113
        fator = self.dados[0].fator_vencimento
        self.assertEqual(fator, 1113)


suite = unittest.TestSuite()
suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestBancoSicoob))
suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestBancoSicoobSkippers))
suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestBancoSicoobVox))

if __name__ == '__main__':
    unittest.main()

