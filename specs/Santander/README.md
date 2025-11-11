# Santander - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 033
- **Nome**: Banco Santander (Brasil) S.A.
- **Classe**: `BoletoSantander`

## Características

O Banco Santander utiliza sistema próprio com as seguintes características:

- **Carteiras suportadas**: 101, 102, 201
- **Formato do nosso número**: 12 ou 13 dígitos + DV
- **Cálculo do DV**: Módulo 11
- **IOS**: Identificador de Operação Santander (1 dígito)

## Exemplo de Uso

```python
from pyboleto.bank.santander import BoletoSantander
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoSantander()

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados bancários
boleto.agencia_cedente = '1333'
boleto.conta_cedente = '0707077'

# IOS - Identificador de Operação Santander
boleto.ios = '0'

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 2952.95

# Nosso número (7 dígitos - será completado com zeros à esquerda)
boleto.nosso_numero = '1234567'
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
    'Multa de 2% após vencimento',
    'Juros de 1% ao mês'
]

# Demonstrativo
boleto.demonstrativo = [
    'Serviço de consultoria - R$ 2.952,95'
]

# Gerar PDF
pdf = BoletoPDF('boleto-santander.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Campos Específicos

### Obrigatórios
- `agencia_cedente`: Agência sem dígito (4 dígitos)
- `conta_cedente`: Conta sem dígito (7 dígitos)
- `nosso_numero`: Número sequencial (até 13 dígitos)
- `ios`: Identificador de Operação Santander (1 dígito, geralmente '0')

### Calculados Automaticamente
- `dv_nosso_numero`: Dígito verificador do nosso número (Módulo 11)
- `barcode`: Código de barras (44 dígitos)
- `linha_digitavel`: Linha digitável formatada

## Formato do Código de Barras

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (033)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-20    | Fixo 9
21-27    | Conta do cedente (7 dígitos)
28-40    | Nosso número (13 dígitos)
41-41    | IOS (1 dígito)
42-44    | Carteira (101, 102, 201)
```

## Formato da Linha Digitável

Exemplo: `03399.07070 77012.345674 00101.000009 1 12340000295295`

```
Campo 1: 03399.07070
  - 033: Código do banco
  - 9: Código da moeda
  - 9: Fixo
  - 07070: Início da conta
  - 0: DV do campo 1

Campo 2: 77012.345674
  - 77: Resto da conta
  - 0123456: Início do nosso número
  - 4: DV do campo 2

Campo 3: 70010.100000
  - 7: Continuação do nosso número
  - 0: IOS
  - 101: Carteira
  - 000009: Fim do nosso número ou código
  - 9: DV do campo 3

Campo 4: 1
  - DV geral do código de barras

Campo 5: 12340000295295
  - 1234: Fator de vencimento
  - 0000295295: Valor (R$ 2.952,95)
```

## IOS - Identificador de Operação Santander

O IOS é um código de 1 dígito que identifica o tipo de operação:

| IOS | Descrição |
|-----|-----------|
| 0 | Cobrança Simples - Sem Registro |
| 2 | Cobrança Simples - Com Registro |
| 3 | Cobrança Caucionada |
| 5 | Cobrança Descontada |
| 6 | Cobrança Vendor |
| 7 | Cobrança Vinculada |

**Nota**: Consulte seu gerente Santander para confirmar qual IOS utilizar.

## Carteiras Disponíveis

| Carteira | Descrição |
|----------|-----------|
| 101 | Cobrança Simples - Eletrônica COM Registro |
| 102 | Cobrança Simples - Sem Registro |
| 201 | Cobrança Penhor Rápida COM Registro |

## Validações

O sistema valida automaticamente:
- Tamanho da agência (4 dígitos)
- Tamanho da conta (7 dígitos)
- IOS válido (1 dígito)
- Nosso número numérico
- Carteira válida

## Exemplo de Teste

```python
def test_linha_digitavel(self):
    # Exemplo com os dados acima
    self.assertEqual(
        boleto.linha_digitavel,
        '03399.07070 77012.345674 00101.000009 1 12340000295295'
    )
```

## Formatos de Saída

### PDF Normal
```python
pdf = BoletoPDF('boleto-santander.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

### Múltiplos Boletos
```python
pdf = BoletoPDF('boletos-santander.pdf')
for boleto in lista_boletos:
    pdf.drawBoleto(boleto)
    pdf.nextPage()
pdf.save()
```

## Referências

- **Documentação oficial**:
  - `specs/Santander/Layout de Cobrança - Código de Barras Santander Setembro 2012 v 2 3.pdf`

- **Testes**: `tests/test_banco_santander.py`
- **Exemplo**: `bin/pdf_pyboleto_sample.py` (função `print_santander`)

## Observações Importantes

1. **Nosso Número**:
   - Pode ter até 13 dígitos
   - É completado com zeros à esquerda se necessário
   - Deve ser único e sequencial

2. **IOS**:
   - Geralmente '0' para cobrança simples
   - Consulte o banco para casos especiais
   - Obrigatório no código de barras

3. **Carteira**:
   - 102 é a mais comum (sem registro)
   - 101 requer envio prévio ao banco
   - Valide com seu gerente qual utilizar

4. **Homologação**:
   - Sempre teste em ambiente de homologação
   - Valide o código de barras com o banco
   - Confirme IOS e carteira corretos

## Particularidades

- O Santander tem regras específicas para formação do nosso número
- O campo livre do código de barras tem estrutura única
- O IOS é exclusivo do Santander
- Alguns convênios podem ter regras adicionais

## Dicas

1. **Controle do Nosso Número**:
   - Mantenha controle rigoroso da sequência
   - Evite duplicatas a todo custo
   - Use banco de dados para controlar

2. **Validação**:
   - Use o validador do Santander antes de produção
   - Teste todos os cenários de pagamento
   - Valide a linha digitável manualmente

3. **Ambiente de Teste**:
   - Solicite acesso ao ambiente de homologação
   - Teste com valores pequenos primeiro
   - Documente todos os testes realizados

4. **Suporte**:
   - Entre em contato com seu gerente de conta
   - Mantenha documentação do convênio atualizada
   - Participe de treinamentos oferecidos pelo banco
