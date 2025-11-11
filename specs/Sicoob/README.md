# Sicoob - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 756
- **Nome**: Banco Cooperativo do Brasil S.A. - BANCOOB
- **Classe**: `BoletoSicoob`

## Características

O Sicoob (Sistema de Cooperativas de Crédito do Brasil) possui características específicas:

- **Carteiras suportadas**: 1 (Simples)
- **Formato do nosso número**: 7 dígitos + DV
- **Modalidade**: 01 (Simples com Registro)
- **Parcela**: 001 (parcela única)

## Exemplo de Uso

```python
from pyboleto.bank.sicoob import BoletoSicoob
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoSicoob()

# Configurar modalidade e parcela
boleto.modalidade = '01'  # Simples com Registro
boleto.parcela = '001'    # Parcela única

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados da cooperativa
boleto.agencia_cedente = '3069'
boleto.conta_cedente = '123456'  # Código do beneficiário

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 150.00

# Nosso número (7 dígitos)
boleto.nosso_numero = '0000123'
boleto.numero_documento = '123'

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
    'Juros de 0,033% ao dia'
]

# Demonstrativo
boleto.demonstrativo = [
    'Serviço prestado - R$ 150,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-sicoob.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Campos Específicos

### Obrigatórios
- `agencia_cedente`: Código da cooperativa (4 dígitos)
- `conta_cedente`: Código do beneficiário/conta
- `modalidade`: Tipo da cobrança (01, 02, etc)
- `parcela`: Número da parcela (001 para única, 002, 003...)
- `nosso_numero`: Número sequencial (7 dígitos)

### Calculados Automaticamente
- `dv_nosso_numero`: Dígito verificador (Módulo 11)
- `barcode`: Código de barras (44 dígitos)
- `linha_digitavel`: Linha digitável formatada

## Formato do Código de Barras

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (756)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-20    | Carteira (1)
21-24    | Agência/Cooperativa
25-26    | Modalidade (01)
27-33    | Código do beneficiário (conta)
34-40    | Nosso número (7 dígitos)
41-43    | Parcela (001)
44-44    | Tipo de cobrança
```

## Formato da Linha Digitável

Exemplo: `75691.10308 69012.345674 00012.310014 X YYYYYYZZZZZZZZ`

```
Campo 1: 75691.10308
  - 756: Código do banco
  - 9: Código da moeda
  - 1: Carteira
  - 1030: Início da agência
  - 8: DV do campo 1

Campo 2: 69012.345674
  - 69: Resto da agência
  - 01: Modalidade
  - 234567: Início do código do beneficiário
  - 4: DV do campo 2

Campo 3: 00012.310014
  - 0: Resto do código do beneficiário
  - 0012345: Nosso número
  - 001: Parcela
  - 4: DV do campo 3

Campo 4: X
  - DV geral do código de barras

Campo 5: YYYYYYZZZZZZZZ
  - YYYYYY: Fator de vencimento
  - ZZZZZZZZ: Valor do documento
```

## Modalidades

| Código | Descrição |
|--------|-----------|
| 01 | Simples com Registro |
| 02 | Simples sem Registro |
| 03 | Garantida Caucionada |
| 04 | Garantida Penhor |
| 05 | Descontada |

**Nota**: A modalidade mais comum é 01 (Simples com Registro).

## Parcelas

- **001**: Parcela única ou primeira parcela
- **002**: Segunda parcela
- **003**: Terceira parcela
- **...**

Para títulos de parcela única, sempre use **001**.

## Validações

O sistema valida automaticamente:
- Tamanho da agência (4 dígitos)
- Tamanho do nosso número (7 dígitos)
- Modalidade válida (2 dígitos)
- Parcela válida (3 dígitos)
- Formato do código do beneficiário

## Formatos de Saída

### PDF Normal
```python
pdf = BoletoPDF('boleto-sicoob.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

### Carnê (Múltiplas Parcelas)
```python
# Exemplo com 3 parcelas
boletos = []
for i in range(1, 4):
    b = BoletoSicoob()
    # ... configuração comum ...
    b.parcela = str(i).zfill(3)  # '001', '002', '003'
    b.nosso_numero = str(1000 + i).zfill(7)
    b.valor_documento = 100.00
    boletos.append(b)

pdf = BoletoPDF('carne-sicoob.pdf')
for boleto in boletos:
    pdf.drawBoleto(boleto)
    pdf.nextPage()
pdf.save()
```

## Referências

- **Documentação oficial**:
  - `specs/Sicoob/Boleto_Sicoob_Real_VOX.pdf`
  - `specs/Sicoob/Boleto_Sicoob_Real_SKIPPERs.pdf`
  - `specs/Sicoob/LEIAUTE COBRANCA SICOOB SISTEMAS DE TERCEIRO.pdf`

- **Testes**: `tests/test_banco_sicoob.py`
- **Exemplos**:
  - `bin/boletoSicoob_vox.py`
  - `bin/boletoSicoob_skippers.py`

## Observações Importantes

1. **Cooperativa**:
   - Cada cooperativa tem seu código (agência)
   - Verifique o código correto com sua cooperativa
   - O código identifica a cooperativa singular

2. **Código do Beneficiário**:
   - Fornecido pela cooperativa no cadastro
   - Substitui o conceito de "conta corrente"
   - Essencial para identificação do título

3. **Nosso Número**:
   - Sequencial de 7 dígitos
   - Controlado pelo beneficiário
   - Deve ser único por cooperativa

4. **Parcelas**:
   - Sistema suporta parcelamento
   - Use 001 para parcela única
   - Mantenha controle das parcelas geradas

## Particularidades do Sicoob

### Estrutura Cooperativista
- Sicoob é uma confederação de cooperativas
- Cada cooperativa tem autonomia
- Regras podem variar por cooperativa

### Integração
- Suporta CNAB 240 e 400
- Arquivo de remessa obrigatório para modalidade 01
- Retorno informa liquidações e rejeitados

### Carteira Única
- Sicoob usa carteira 1 (simples)
- Modalidade define o tipo de cobrança
- Mais simples que outros bancos

## Dicas

1. **Cadastro**:
   - Solicite código do beneficiário à cooperativa
   - Confirme modalidade permitida
   - Valide se precisa de convênio específico

2. **Nosso Número**:
   - Use sequência numérica simples
   - Comece com zeros à esquerda (0000001)
   - Documente último número usado

3. **Parcelas**:
   - Para carnês, gere todos os boletos juntos
   - Mantenha rastreabilidade entre parcelas
   - Use número_documento para agrupar parcelas

4. **Homologação**:
   - Teste com sua cooperativa
   - Valide código de barras
   - Confirme recebimento no sistema da cooperativa

## Arquivos CNAB

### Remessa
```
- Layout 240 ou 400 posições
- Obrigatório para modalidade 01
- Envia títulos para registro
```

### Retorno
```
- Confirmações de registro
- Liquidações
- Alterações e baixas
```

## Suporte

- **Cooperativa Local**: Primeiro contato para dúvidas
- **Sicoob Central**: Questões técnicas de integração
- **Documentação**: Consulte os PDFs em specs/Sicoob/

## Exemplos Específicos

### Boleto VOX
Ver exemplo completo em: `bin/boletoSicoob_vox.py`

### Boleto SKIPPERS
Ver exemplo completo em: `bin/boletoSicoob_skippers.py`

Estes exemplos mostram implementações reais com dados específicos de diferentes cooperativas.
