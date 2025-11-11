# Caixa Econômica Federal - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 104
- **Nome**: Caixa Econômica Federal
- **Classe**: `BoletoCaixa` e `BoletoCaixaSigcb`

## Características

A Caixa possui dois sistemas principais de cobrança:

1. **SINCO** (Sistema de Cobrança): Utiliza `BoletoCaixa`
2. **SIGCB** (Sistema de Gestão de Cobrança Bancária): Utiliza `BoletoCaixaSigcb`

### Características Gerais
- **Carteiras suportadas**: SR (Sem Registro), CR (Com Registro), CS, RG
- **Formato do nosso número**: Varia conforme a modalidade
- **CNAB**: Suporta formatos 240 e 400 posições

## Exemplo de Uso - SINCO (Sem Registro)

```python
from pyboleto.bank.caixa import BoletoCaixa
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoCaixa()

# Configurar carteira SR (Sem Registro)
boleto.carteira = 'SR'

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados bancários
boleto.agencia_cedente = '1565'
boleto.conta_cedente = '414-3'

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 255.00

# Nosso número (10 dígitos para SR)
boleto.nosso_numero = '8019525086'
boleto.numero_documento = '8019525086'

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
    'Serviço prestado - R$ 255,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-caixa.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Exemplo de Uso - SIGCB

```python
from pyboleto.bank.caixa_sigcb import BoletoCaixaSigcb
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoCaixaSigcb()

# Configurar carteira
boleto.carteira = 'CR'

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Código do beneficiário (fornecido pela Caixa)
boleto.codigo_beneficiario = '123456'

# Dados bancários
boleto.agencia_cedente = '1565'
boleto.conta_cedente = '00000000414'

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 255.00

# Nosso número SIGCB
boleto.nosso_numero = '14000000001234567'

# Dados do sacado
boleto.sacado = [
    'João da Silva',
    'Rua Cliente, 456 - Bairro - Cidade/UF - CEP: 12345-678',
    'CPF: 123.456.789-00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-caixa-sigcb.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Carteiras e Modalidades

### SINCO - Cobrança Sem Registro (SR)
- **Nosso Número**: 10 dígitos
- **Características**:
  - Não requer envio prévio ao banco
  - Cobrança direta no caixa
  - Identificação pelo código de barras

### SIGCB - Cobrança Com Registro (CR)
- **Nosso Número**: 17 dígitos
- **Formato**: EMCCCCCCCCCCCCCCCCC
  - EM: Modalidade (14, 24, etc)
  - CCCC...: Número sequencial
- **Características**:
  - Requer cadastro prévio via arquivo CNAB
  - Maior controle sobre o título
  - Permite alterações e baixas

### Outras Modalidades
- **CS**: Cobrança Simples
- **RG**: Cobrança Registrada

## Campos Específicos

### BoletoCaixa (SINCO)
- `carteira`: 'SR' para Sem Registro
- `nosso_numero`: 10 dígitos numéricos
- `agencia_cedente`: 4 dígitos
- `conta_cedente`: Conta com DV (formato: 000-0)

### BoletoCaixaSigcb
- `carteira`: 'CR', 'CS', 'RG', etc
- `codigo_beneficiario`: Código fornecido pela Caixa (6 dígitos)
- `nosso_numero`: 17 dígitos (formato: EMCCCCCCCCCCCCCCCCC)
- `agencia_cedente`: 4 dígitos
- `conta_cedente`: 11 dígitos

## Formato do Código de Barras SINCO

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (104)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-29    | Nosso número (10 dígitos)
30-33    | Agência
34-43    | Conta do cedente
44-44    | DV do campo livre
```

## Formato do Código de Barras SIGCB

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (104)
04-04    | Código da moeda (9)
05-05    | Dígito verificador
06-09    | Fator de vencimento
10-19    | Valor do documento
20-25    | Código do beneficiário
26-26    | DV do código do beneficiário
27-29    | Modalidade (3 dígitos)
30-43    | Nosso número (14 dígitos)
44-44    | Modalidade de emissão
```

## Formatos de Saída

### PDF Normal
```python
pdf = BoletoPDF('boleto-caixa.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

### PDF Carnê (2 por página)
```python
pdf = BoletoPDF('carne-caixa.pdf', formato_carne=True)
for i in range(0, len(boletos), 2):
    pdf.drawBoletoCarneDuplo(boletos[i], boletos[i+1])
    pdf.nextPage()
pdf.save()
```

## Validações

O sistema valida automaticamente:
- Tamanho do nosso número conforme modalidade
- Formato da agência (4 dígitos)
- Formato da conta conforme sistema (SINCO ou SIGCB)
- Código do beneficiário (quando aplicável)

## Referências

- **Documentação oficial**:
  - `specs/Caixa/Manual_CAIXA.PDF`
  - `specs/Caixa/CEF-SIGCB.doc`
  - `specs/Caixa/CEF-SINCO Cnab240.pdf`
  - `specs/Caixa/CNAB240_SINCO.pdf`
  - `specs/Caixa/Codigo_Barras_Bloquetos_Cobranca_sem_Registro_SINCO.pdf`
  - `specs/Caixa/Manual Codigo de Barras.doc`

- **Testes**: `tests/test_banco_caixa.py`
- **Exemplo**: `bin/pdf_pyboleto_sample.py` (função `print_caixa`)

## Observações Importantes

### SINCO (Sem Registro)
- Ideal para volumes menores
- Não requer integração CNAB
- Pagamento identificado pelo código de barras
- Nosso número deve ser único

### SIGCB (Com Registro)
- Obrigatório para volumes maiores
- Requer integração via arquivo CNAB
- Permite controle total do título
- Necessita homologação prévia

## Dicas

1. **Escolha do Sistema**:
   - SINCO: Volumes baixos, sem integração
   - SIGCB: Volumes altos, integração completa

2. **Homologação**:
   - Solicite acesso ao ambiente de testes
   - Valide o código de barras antes de produção
   - Teste todos os cenários de pagamento

3. **Nosso Número**:
   - SINCO: 10 dígitos sequenciais
   - SIGCB: 17 dígitos (modalidade + sequencial)
   - Mantenha controle rigoroso da sequência

4. **Código do Beneficiário**:
   - Fornecido pela Caixa no cadastro
   - Essencial para SIGCB
   - Validado no código de barras

## Modalidades SIGCB

| Código | Descrição |
|--------|-----------|
| 14 | Cobrança Registrada |
| 24 | Cobrança Sem Registro |
| 11 | Cobrança Rápida |
| 21 | Cobrança Sem Registro Rápida |

## Arquivos CNAB

Para integração SIGCB:
- **Remessa**: Arquivo de envio de títulos
- **Retorno**: Arquivo de confirmação/baixa
- **Formato 240**: Layout moderno
- **Formato 400**: Layout legado

Consulte as especificações em `specs/Caixa/` para detalhes dos layouts.
