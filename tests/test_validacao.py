# -*- coding: utf-8 -*-
import unittest
import datetime

from pyboleto.data import BoletoData, BoletoException


class TestValidacaoDatas(unittest.TestCase):
    """Testes para validação de datas de desconto, multa e juros"""

    def setUp(self):
        self.boleto = BoletoData()
        self.boleto.data_vencimento = datetime.date(2024, 12, 31)

    def test_data_desconto_valida_antes_vencimento(self):
        """Desconto com data anterior ao vencimento deve ser válido"""
        self.boleto.data_desconto = datetime.date(2024, 12, 25)
        # Não deve lançar exceção
        self.boleto.validar_datas()

    def test_data_desconto_valida_igual_vencimento(self):
        """Desconto com data igual ao vencimento deve ser válido"""
        self.boleto.data_desconto = datetime.date(2024, 12, 31)
        # Não deve lançar exceção
        self.boleto.validar_datas()

    def test_data_desconto_invalida_depois_vencimento(self):
        """Desconto com data posterior ao vencimento deve ser inválido"""
        self.boleto.data_desconto = datetime.date(2025, 1, 5)
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('data_desconto', str(cm.exception))
        self.assertIn('anterior ou igual', str(cm.exception))

    def test_data_desconto_sem_vencimento(self):
        """Desconto sem data de vencimento deve ser inválido"""
        self.boleto.data_vencimento = None
        self.boleto.data_desconto = datetime.date(2024, 12, 25)
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('data_vencimento deve ser informada', str(cm.exception))

    def test_data_desconto_tipo_invalido(self):
        """Data de desconto deve ser datetime.date"""
        self.boleto.data_desconto = "2024-12-25"
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('datetime.date', str(cm.exception))

    def test_data_multa_valida_igual_vencimento(self):
        """Multa com data igual ao vencimento deve ser válida"""
        self.boleto.data_multa = datetime.date(2024, 12, 31)
        # Não deve lançar exceção
        self.boleto.validar_datas()

    def test_data_multa_valida_depois_vencimento(self):
        """Multa com data posterior ao vencimento deve ser válida"""
        self.boleto.data_multa = datetime.date(2025, 1, 1)
        # Não deve lançar exceção
        self.boleto.validar_datas()

    def test_data_multa_invalida_antes_vencimento(self):
        """Multa com data anterior ao vencimento deve ser inválida"""
        self.boleto.data_multa = datetime.date(2024, 12, 25)
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('data_multa', str(cm.exception))
        self.assertIn('posterior ou igual', str(cm.exception))

    def test_data_multa_sem_vencimento(self):
        """Multa sem data de vencimento deve ser inválida"""
        self.boleto.data_vencimento = None
        self.boleto.data_multa = datetime.date(2025, 1, 1)
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('data_vencimento deve ser informada', str(cm.exception))

    def test_data_multa_tipo_invalido(self):
        """Data de multa deve ser datetime.date"""
        self.boleto.data_multa = "2025-01-01"
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('datetime.date', str(cm.exception))

    def test_data_juros_valida_igual_vencimento(self):
        """Juros com data igual ao vencimento deve ser válido"""
        self.boleto.data_juros = datetime.date(2024, 12, 31)
        # Não deve lançar exceção
        self.boleto.validar_datas()

    def test_data_juros_valida_depois_vencimento(self):
        """Juros com data posterior ao vencimento deve ser válido"""
        self.boleto.data_juros = datetime.date(2025, 1, 1)
        # Não deve lançar exceção
        self.boleto.validar_datas()

    def test_data_juros_invalida_antes_vencimento(self):
        """Juros com data anterior ao vencimento deve ser inválido"""
        self.boleto.data_juros = datetime.date(2024, 12, 25)
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('data_juros', str(cm.exception))
        self.assertIn('posterior ou igual', str(cm.exception))

    def test_data_juros_sem_vencimento(self):
        """Juros sem data de vencimento deve ser inválido"""
        self.boleto.data_vencimento = None
        self.boleto.data_juros = datetime.date(2025, 1, 1)
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('data_vencimento deve ser informada', str(cm.exception))

    def test_data_juros_tipo_invalido(self):
        """Data de juros deve ser datetime.date"""
        self.boleto.data_juros = "2025-01-01"
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_datas()
        self.assertIn('datetime.date', str(cm.exception))


class TestValidacaoTipos(unittest.TestCase):
    """Testes para validação de tipos de desconto, multa e juros"""

    def setUp(self):
        self.boleto = BoletoData()

    # Testes para tipo_desconto
    def test_tipo_desconto_valor_fixo_valido(self):
        """Tipo desconto 1 (valor fixo) com valor_desconto deve ser válido"""
        self.boleto.tipo_desconto = 1
        self.boleto.valor_desconto = 10.00
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_desconto_valor_fixo_sem_valor(self):
        """Tipo desconto 1 (valor fixo) sem valor_desconto deve ser inválido"""
        self.boleto.tipo_desconto = 1
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('valor_desconto deve ser informado', str(cm.exception))

    def test_tipo_desconto_percentual_valido(self):
        """Tipo desconto 2 (percentual) com percentual_desconto deve ser válido"""
        self.boleto.tipo_desconto = 2
        self.boleto.percentual_desconto = 5.0
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_desconto_percentual_sem_percentual(self):
        """Tipo desconto 2 (percentual) sem percentual_desconto deve ser inválido"""
        self.boleto.tipo_desconto = 2
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('percentual_desconto deve ser informado', str(cm.exception))

    def test_tipo_desconto_percentual_invalido_zero(self):
        """Percentual de desconto zero deve ser inválido"""
        self.boleto.tipo_desconto = 2
        self.boleto.percentual_desconto = 0
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('percentual_desconto deve estar entre 0 e 100', str(cm.exception))

    def test_tipo_desconto_percentual_invalido_maior_100(self):
        """Percentual de desconto maior que 100 deve ser inválido"""
        self.boleto.tipo_desconto = 2
        self.boleto.percentual_desconto = 101
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('percentual_desconto deve estar entre 0 e 100', str(cm.exception))

    def test_tipo_desconto_percentual_por_dia_valido(self):
        """Tipo desconto 3 (percentual por dia) com percentual_desconto deve ser válido"""
        self.boleto.tipo_desconto = 3
        self.boleto.percentual_desconto = 0.5
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_desconto_invalido(self):
        """Tipo desconto inválido deve lançar exceção"""
        self.boleto.tipo_desconto = 5
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('tipo_desconto deve ser 1', str(cm.exception))

    # Testes para tipo_multa
    def test_tipo_multa_valor_fixo_valido(self):
        """Tipo multa 1 (valor fixo) com valor_multa deve ser válido"""
        self.boleto.tipo_multa = 1
        self.boleto.valor_multa = 10.00
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_multa_valor_fixo_sem_valor(self):
        """Tipo multa 1 (valor fixo) sem valor_multa deve ser inválido"""
        self.boleto.tipo_multa = 1
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('valor_multa deve ser informado', str(cm.exception))

    def test_tipo_multa_percentual_valido(self):
        """Tipo multa 2 (percentual) com percentual_multa deve ser válido"""
        self.boleto.tipo_multa = 2
        self.boleto.percentual_multa = 2.0
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_multa_percentual_sem_percentual(self):
        """Tipo multa 2 (percentual) sem percentual_multa deve ser inválido"""
        self.boleto.tipo_multa = 2
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('percentual_multa deve ser informado', str(cm.exception))

    def test_tipo_multa_percentual_invalido_zero(self):
        """Percentual de multa zero deve ser inválido"""
        self.boleto.tipo_multa = 2
        self.boleto.percentual_multa = 0
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('percentual_multa deve estar entre 0 e 100', str(cm.exception))

    def test_tipo_multa_percentual_invalido_maior_100(self):
        """Percentual de multa maior que 100 deve ser inválido"""
        self.boleto.tipo_multa = 2
        self.boleto.percentual_multa = 101
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('percentual_multa deve estar entre 0 e 100', str(cm.exception))

    def test_tipo_multa_invalido(self):
        """Tipo multa inválido deve lançar exceção"""
        self.boleto.tipo_multa = 3
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('tipo_multa deve ser 1', str(cm.exception))

    # Testes para tipo_juros
    def test_tipo_juros_valor_diario_valido(self):
        """Tipo juros 1 (valor diário) com valor_juros deve ser válido"""
        self.boleto.tipo_juros = 1
        self.boleto.valor_juros = 0.50
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_juros_valor_diario_sem_valor(self):
        """Tipo juros 1 (valor diário) sem valor_juros deve ser inválido"""
        self.boleto.tipo_juros = 1
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('valor_juros deve ser informado', str(cm.exception))

    def test_tipo_juros_taxa_mensal_valido(self):
        """Tipo juros 2 (taxa mensal) com taxa_juros deve ser válido"""
        self.boleto.tipo_juros = 2
        self.boleto.taxa_juros = 1.5
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_juros_taxa_mensal_sem_taxa(self):
        """Tipo juros 2 (taxa mensal) sem taxa_juros deve ser inválido"""
        self.boleto.tipo_juros = 2
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('taxa_juros deve ser informada', str(cm.exception))

    def test_tipo_juros_percentual_diario_valido(self):
        """Tipo juros 3 (percentual diário) com taxa_juros deve ser válido"""
        self.boleto.tipo_juros = 3
        self.boleto.taxa_juros = 0.033
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_juros_taxa_diaria_valido(self):
        """Tipo juros 4 (taxa diária) com taxa_juros deve ser válido"""
        self.boleto.tipo_juros = 4
        self.boleto.taxa_juros = 0.05
        # Não deve lançar exceção
        self.boleto.validar_tipos()

    def test_tipo_juros_taxa_invalida_zero(self):
        """Taxa de juros zero deve ser inválida"""
        self.boleto.tipo_juros = 2
        self.boleto.taxa_juros = 0
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('taxa_juros deve ser maior que 0', str(cm.exception))

    def test_tipo_juros_taxa_invalida_negativa(self):
        """Taxa de juros negativa deve ser inválida"""
        self.boleto.tipo_juros = 2
        self.boleto.taxa_juros = -1.5
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('taxa_juros deve ser maior que 0', str(cm.exception))

    def test_tipo_juros_invalido(self):
        """Tipo juros inválido deve lançar exceção"""
        self.boleto.tipo_juros = 5
        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar_tipos()
        self.assertIn('tipo_juros deve ser 1', str(cm.exception))


class TestValidacaoCompleta(unittest.TestCase):
    """Testes para validação completa (validar)"""

    def setUp(self):
        self.boleto = BoletoData()
        self.boleto.data_vencimento = datetime.date(2024, 12, 31)

    def test_validacao_completa_sucesso(self):
        """Validação completa com todos os campos válidos"""
        self.boleto.data_desconto = datetime.date(2024, 12, 25)
        self.boleto.tipo_desconto = 2
        self.boleto.percentual_desconto = 5.0

        self.boleto.data_multa = datetime.date(2025, 1, 1)
        self.boleto.tipo_multa = 2
        self.boleto.percentual_multa = 2.0

        self.boleto.data_juros = datetime.date(2025, 1, 1)
        self.boleto.tipo_juros = 2
        self.boleto.taxa_juros = 1.0

        # Não deve lançar exceção
        self.boleto.validar()

    def test_validacao_completa_erro_data(self):
        """Validação completa com erro em data"""
        self.boleto.data_desconto = datetime.date(2025, 1, 5)
        self.boleto.tipo_desconto = 2
        self.boleto.percentual_desconto = 5.0

        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar()
        self.assertIn('data_desconto', str(cm.exception))

    def test_validacao_completa_erro_tipo(self):
        """Validação completa com erro em tipo"""
        self.boleto.data_desconto = datetime.date(2024, 12, 25)
        self.boleto.tipo_desconto = 2
        # Falta percentual_desconto

        with self.assertRaises(BoletoException) as cm:
            self.boleto.validar()
        self.assertIn('percentual_desconto', str(cm.exception))


suite = unittest.TestLoader().loadTestsFromModule(__import__(__name__))

if __name__ == '__main__':
    unittest.main()
