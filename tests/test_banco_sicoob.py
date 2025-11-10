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
    """Testes para boleto real - ESCOLA SKIPPER'S (padrão clássico use_dv=False)

    Baseado em: specs/Sicoob/Boleto_Sicoob_Real_SKIPPERs.pdf
    """

    def setUp(self):
        # Boleto SKIPPERS - padrão clássico (use_dv=False)
        d = BoletoSicoob(use_dv=False)
        d.cedente = "ESCOLA SKIPPER'S BILINGUE DE EDUCACAO INFANTIL E E"
        d.cedente_documento = "35.313.823/0001-51"
        d.agencia_cedente = '3175'
        d.conta_cedente = '1063679'
        d.codigo_beneficiario = '559610'
        d.carteira = '1'
        d.nosso_numero = '139'
        d.numero_documento = '2126'
        d.data_vencimento = datetime.date(2025, 11, 5)
        d.data_documento = datetime.date(2025, 10, 21)
        d.data_processamento = datetime.date(2025, 10, 21)
        d.valor_documento = 1389.50
        d.sacado = [
            "M&S DO BRASIL LTDA - CNPJ: 05.230.380/0001-74",
            "RUA PROFESSOR MARCIANO TAO 399 - SANTA LUZIA",
            "SETE LAGOAS - MG - CEP: 35700-063"
        ]

        self.dados = [d]

    def test_linha_digitavel_skippers(self):
        """Testa linha digitável do boleto SKIPPERS"""
        # Linha esperada do boleto real
        self.assertEqual(
            self.dados[0].linha_digitavel,
            '75691.31753 01055.961005 00013.980016 1 12560000138950'
        )

    def test_nosso_numero_formatado_skippers(self):
        """Testa formatação do nosso número SKIPPERS"""
        # Padrão clássico: sem espaço, sem zeros à esquerda
        self.assertEqual(self.dados[0].nosso_numero_formatado, '139-8')

    def test_campo_livre_skippers(self):
        """Testa campo livre do boleto SKIPPERS"""
        # Primeiro dígito '1' (carteira), modalidade '01'
        self.assertEqual(
            self.dados[0].campo_livre,
            '1317501055961000001398001'
        )

    def test_agencia_skippers(self):
        """Testa agência SKIPPERS"""
        self.assertEqual(self.dados[0].agencia_cedente, '3175')

    def test_codigo_beneficiario_skippers(self):
        """Testa código beneficiário SKIPPERS"""
        self.assertEqual(self.dados[0].codigo_beneficiario, '0559610')

    def test_dv_nosso_numero_skippers(self):
        """Testa DV do nosso número SKIPPERS"""
        self.assertEqual(self.dados[0].dv_nosso_numero, 8)

    def test_modalidade_skippers(self):
        """Testa modalidade SKIPPERS (padrão clássico)"""
        # use_dv=False + carteira='1' = modalidade '01'
        self.assertEqual(self.dados[0].modalidade, '01')


class TestBancoSicoobVox(BoletoTestCase):
    """Testes para boleto real - UWBR VOX (padrão clássico use_dv=False)

    Baseado em: specs/Sicoob/Boleto_Sicoob_Real_VOX.pdf
    """

    def setUp(self):
        # Boleto VOX - padrão clássico (use_dv=False)
        d = BoletoSicoob(use_dv=False)
        d.cedente = 'UWBR Vox Telecomunicacoes S/A'
        d.cedente_documento = "12.105.570/0001-25"
        d.agencia_cedente = '4092'
        d.conta_cedente = '0'
        d.codigo_beneficiario = '834467'
        d.carteira = '1'
        d.nosso_numero = '374875'
        d.numero_documento = '1/FAT250428093704103'
        d.data_vencimento = datetime.date(2025, 5, 10)
        d.data_documento = datetime.date(2025, 4, 28)
        d.data_processamento = datetime.date(2025, 5, 7)
        d.valor_documento = 51.23
        d.sacado = [
            "MAXWELL DA SILVA OLIVEIRA - CPF: 850.761.716-68",
            "RUA PRESIDENTE KENNEDY, 126 - PAPAVENTO",
            "Sete Lagoas - MG - CEP: 35700-483"
        ]

        self.dados = [d]

    def test_linha_digitavel_vox(self):
        """Testa linha digitável do boleto VOX"""
        # Linha esperada do boleto real
        self.assertEqual(
            self.dados[0].linha_digitavel,
            '75691.40929 01083.446706 37487.520019 3 10770000005123'
        )

    def test_nosso_numero_formatado_vox(self):
        """Testa formatação do nosso número VOX"""
        # Padrão clássico: sem espaço, sem zeros à esquerda
        self.assertEqual(self.dados[0].nosso_numero_formatado, '374875-2')

    def test_campo_livre_vox(self):
        """Testa campo livre do boleto VOX"""
        # Primeiro dígito '1' (carteira), modalidade '01'
        self.assertEqual(
            self.dados[0].campo_livre,
            '1409201083446703748752001'
        )

    def test_agencia_vox(self):
        """Testa agência VOX"""
        self.assertEqual(self.dados[0].agencia_cedente, '4092')

    def test_codigo_beneficiario_vox(self):
        """Testa código beneficiário VOX"""
        self.assertEqual(self.dados[0].codigo_beneficiario, '0834467')

    def test_dv_nosso_numero_vox(self):
        """Testa DV do nosso número VOX"""
        self.assertEqual(self.dados[0].dv_nosso_numero, 2)

    def test_modalidade_vox(self):
        """Testa modalidade VOX (padrão clássico)"""
        # use_dv=False + carteira='1' = modalidade '01'
        self.assertEqual(self.dados[0].modalidade, '01')

    def test_fator_vencimento_vox(self):
        """Testa fator de vencimento VOX"""
        # Data 10/05/2025 = 1077 (ainda no período 1)
        fator = self.dados[0].fator_vencimento
        self.assertEqual(fator, 1077)


suite = unittest.TestSuite()
suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestBancoSicoob))
suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestBancoSicoobSkippers))
suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestBancoSicoobVox))

if __name__ == '__main__':
    unittest.main()

