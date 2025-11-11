# Itaú - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 341
- **Nome**: Itaú Unibanco S.A.
- **Classe**: `BoletoItau`

## Características

O Banco Itaú utiliza um sistema próprio de validação e geração de boletos com as seguintes características:

- **Carteiras suportadas**: 109, 175, 174, 178, 104, 112, 115, 188, 147, 102, 103, 111, 121, 180
- **Formato do nosso número**: Numérico com até 8 dígitos + DV
- **Cálculo do DV**: Módulo 10
- **DV da agência/conta**: Módulo 10

## Exemplo de Uso

```python
from pyboleto.bank.itau import BoletoItau
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoItau()

# Configurar carteira
boleto.carteira = '109'

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados bancários
boleto.agencia_cedente = '0293'
boleto.conta_cedente = '01328'
boleto.conta_cedente_dv = '1'

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 100.00
boleto.nosso_numero = '12345678'
boleto.numero_documento = '12345'

# Dados do sacado
boleto.sacado = [
    'João da Silva',
    'Rua Cliente, 456 - Bairro - Cidade/UF - CEP: 12345-678',
    'CPF: 123.456.789-00'
]

# Instruções
boleto.instrucoes = [
    'Não receber após o vencimento',
    'Multa de 2% após vencimento'
]

# Demonstrativo
boleto.demonstrativo = [
    'Serviço de consultoria - R$ 100,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-itau.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Campos Específicos

### Obrigatórios
- `carteira`: Código da carteira (string)
- `agencia_cedente`: Agência sem dígito (4 dígitos)
- `conta_cedente`: Conta sem dígito (5 dígitos)
- `conta_cedente_dv`: Dígito verificador da conta
- `nosso_numero`: Número sequencial (até 8 dígitos)

### Calculados Automaticamente
- `dv_nosso_numero`: Dígito verificador do nosso número (Módulo 10)
- `dv_agencia_conta_cedente`: Dígito verificador da agência/conta (Módulo 10)
- `barcode`: Código de barras (44 dígitos)
- `linha_digitavel`: Linha digitável formatada

## Formato do Código de Barras

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (341)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-22    | Carteira
23-30    | Nosso número
31-34    | Agência
35-39    | Conta
40-40    | DV da agência/conta
41-43    | Zeros
44-44    | Carteira
```

## Formato da Linha Digitável

Exemplo: `34191.09008 00015.710296 30132.810000 4 43950000002980`

```
Campo 1: 34191.09008
  - 341: Código do banco
  - 9: Código da moeda
  - 109: Carteira
  - 00: Primeiros dígitos do nosso número
  - 8: DV do campo 1

Campo 2: 00015.710296
  - Continuação do nosso número e agência
  - 6: DV do campo 2

Campo 3: 30132.810000
  - Conta e carteira
  - 0: DV do campo 3

Campo 4: 4
  - DV geral do código de barras

Campo 5: 43950000002980
  - 4395: Fator de vencimento
  - 0000002980: Valor (R$ 29,80)
```

## Carteiras Disponíveis

| Carteira | Descrição |
|----------|-----------|
| 109 | Cobrança Simples - Rápida com Registro |
| 175 | Cobrança Simples - Sem Registro |
| 174 | Cobrança Simples - Eletrônica com Registro |
| 178 | Cobrança Simples - Direta Eletrônica sem Registro |
| 104 | Cobrança Simples - Rápida sem Registro |
| 112 | Cobrança Simples - Escritural Eletrônica |
| 115 | Cobrança Simples - Dólar com Registro |
| 188 | Cobrança Simples - Direta Eletrônica Dólar |
| 147 | Cobrança Simples - Escritural com Registro |
| 102 | Cobrança Simples |
| 103 | Cobrança Simples |
| 111 | Cobrança Simples - Títulos em Custódia |
| 121 | Cobrança Simples - Sem Registro Seguradora |
| 180 | Cobrança Simples - Direta com Registro |

## Validações

O sistema valida automaticamente:
- Tamanho da agência (4 dígitos)
- Tamanho da conta (5 dígitos)
- Carteira válida
- Nosso número numérico

## Testes

Exemplo de teste unitário disponível em: `tests/test_banco_itau.py`

```python
def test_linha_digitavel(self):
    # Testa geração da linha digitável
    self.assertEqual(
        boleto.linha_digitavel,
        '34191.09008 00015.710296 30132.810000 4 43950000002980'
    )

def test_codigo_de_barras(self):
    # Testa geração do código de barras
    self.assertEqual(
        boleto.barcode,
        '34194439500000029801090000015710293013281000'
    )
```

## Referências

- Documentação oficial disponível em: `specs/Itau/cobranca_cnab240.pdf`
- Testes: `tests/test_banco_itau.py`
- Exemplo: `bin/pdf_pyboleto_sample.py` (função `print_itau`)

## Observações

- O Itaú requer cadastro prévio da carteira junto ao banco
- Sempre homologue com dados reais antes de produção
- Alguns tipos de carteira podem ter regras específicas adicionais
- Consulte seu gerente para validar qual carteira utilizar
