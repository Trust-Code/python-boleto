# Bradesco - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 237
- **Nome**: Banco Bradesco S.A.
- **Classe**: `BoletoBradesco`

## Características

O Banco Bradesco utiliza sistema próprio com as seguintes características:

- **Carteiras suportadas**: 06, 09, 19, 21, 22, entre outras
- **Formato do nosso número**: 11 dígitos numéricos + DV
- **Cálculo do DV**: Módulo 11
- **Formato da agência**: 4 dígitos + DV (formato: 0000-0)
- **Formato da conta**: 7 dígitos + DV (formato: 0000000-0)

## Exemplo de Uso

```python
from pyboleto.bank.bradesco import BoletoBradesco
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoBradesco()

# Configurar carteira
boleto.carteira = '06'

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados bancários (com dígitos)
boleto.agencia_cedente = '0278-0'
boleto.conta_cedente = '0043905-3'

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 1000.00

# Nosso número (11 dígitos)
boleto.nosso_numero = '11120116685'
boleto.numero_documento = '11120116685'

# Dados do sacado
boleto.sacado = [
    'João da Silva',
    'Rua Cliente, 456 - Bairro - Cidade/UF - CEP: 12345-678',
    'CPF: 123.456.789-00'
]

# Instruções
boleto.instrucoes = [
    'Não receber após o vencimento',
    'Multa de 2% após vencimento',
    'Juros de 1% ao mês'
]

# Demonstrativo
boleto.demonstrativo = [
    'Serviço de consultoria - R$ 1.000,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-bradesco.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Formato Carnê (2 boletos por página)

```python
# Criar lista de boletos
boletos = [boleto1, boleto2]  # Quantidade par

# Gerar PDF formato carnê
pdf = BoletoPDF('carne-bradesco.pdf', formato_carne=True)
for i in range(0, len(boletos), 2):
    pdf.drawBoletoCarneDuplo(boletos[i], boletos[i+1])
    pdf.nextPage()
pdf.save()
```

## Campos Específicos

### Obrigatórios
- `carteira`: Código da carteira (string de 2 dígitos)
- `agencia_cedente`: Agência com dígito (formato: 0000-0)
- `conta_cedente`: Conta com dígito (formato: 0000000-0)
- `nosso_numero`: Número sequencial (11 dígitos)

### Calculados Automaticamente
- `dv_nosso_numero`: Dígito verificador do nosso número (Módulo 11)
- `barcode`: Código de barras (44 dígitos)
- `linha_digitavel`: Linha digitável formatada

## Formato do Código de Barras

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (237)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-23    | Agência (sem DV)
24-25    | Carteira
26-36    | Nosso número (11 dígitos)
37-43    | Conta (sem DV)
44-44    | Zero fixo
```

## Carteiras Disponíveis

| Carteira | Descrição |
|----------|-----------|
| 06 | Cobrança Simples - Com Registro |
| 09 | Cobrança Simples - Sem Registro |
| 19 | Cobrança Simples - Setor Público |
| 21 | Cobrança Simples - Vendor |
| 22 | Cobrança Simples - Vendor a Termo |

## Validações

O sistema valida automaticamente:
- Formato da agência (0000-0)
- Formato da conta (0000000-0)
- Tamanho do nosso número (11 dígitos)
- Carteira válida
- Nosso número numérico

## Exemplos de Teste

```python
def test_linha_digitavel(self):
    # Exemplo de linha digitável válida
    # 23790.06063 01111.201169 68004.390533 1 44390000215841
    pass

def test_agencia_conta(self):
    # Agência no formato: 0278-0
    # Conta no formato: 0043905-3
    pass
```

## Formatos de Saída

### PDF Normal
- Uma página por boleto
- Formato A4
- Todas as informações visíveis

### PDF Carnê
- Dois boletos por página
- Formato A4 dividido
- Ideal para impressão em lote

## Referências

- **Documentação oficial**:
  - `specs/Bradesco/Layout Cobranca e Boleto Completo BRADESCO_ATUALIZADO.pdf`
  - `specs/Bradesco/Manual_BRADESCO.PDF`
  - `specs/Bradesco/Boleto_formulas_layout_bradesco.doc`
  - `specs/Bradesco/Layout_Bradesco_ArqRetorno.pdf`

- **Testes**: `tests/test_banco_bradesco.py`
- **Exemplo**: `bin/pdf_pyboleto_sample.py` (função `print_bradesco`)

## Observações Importantes

- O Bradesco exige cadastro prévio da carteira
- O formato agência-conta DEVE incluir o dígito verificador
- Sempre homologue com o banco antes de produção
- Nosso número deve ser único e sequencial
- Para carteiras com registro, o boleto deve ser enviado ao banco antes da cobrança

## Dicas

1. **Ambiente de Homologação**: Solicite ao banco acesso ao ambiente de testes
2. **Validação**: Use o validador de código de barras do Bradesco antes de produzir
3. **Sequencial**: Mantenha controle rigoroso do nosso_numero para evitar duplicatas
4. **Formato**: Respeite os formatos de agência e conta com dígitos verificadores
