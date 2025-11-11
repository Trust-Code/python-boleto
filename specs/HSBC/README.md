# HSBC - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 399
- **Nome**: HSBC Bank Brasil S.A.
- **Classe**: `BoletoHsbc`

## Características

O HSBC utiliza sistema próprio com as seguintes características:

- **Carteiras suportadas**: CNR (Cobrança Não Registrada), CSB (Cobrança Sem Papel)
- **Formato do nosso número**: 13 dígitos (5 do código cedente + 5 sequenciais + 2 vencimento + 1 DV)
- **Código do cedente**: 7 dígitos fornecido pelo banco

## Exemplo de Uso - Cobrança Sem Registro

```python
from pyboleto.bank.hsbc import BoletoHsbc
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoHsbc()

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados bancários
boleto.agencia_cedente = '0000'
boleto.conta_cedente = '1234567'  # Código do cedente (7 dígitos)

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 500.00

# Nosso número (5 dígitos sequenciais)
boleto.nosso_numero = '00001'
boleto.numero_documento = '1'

# Carteira
boleto.carteira = 'CNR'  # Cobrança Não Registrada

# Tipo de data
boleto.tipo_data = '4'  # 4 = data de vencimento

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
    'Serviço prestado - R$ 500,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-hsbc.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Exemplo - Cobrança Com Registro

```python
from pyboleto.bank.hsbc import BoletoHsbc
from pyboleto.pdf import BoletoPDF
import datetime

boleto = BoletoHsbc()
# ... configuração básica ...

boleto.carteira = 'CSB'  # Cobrança Sem Papel (com registro)
boleto.tipo_data = '4'

# Gerar PDF
pdf = BoletoPDF('boleto-hsbc-registrado.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Campos Específicos

### Obrigatórios
- `agencia_cedente`: Código da agência (4 dígitos, pode ser '0000')
- `conta_cedente`: Código do cedente (7 dígitos)
- `nosso_numero`: Número sequencial (5 dígitos)
- `carteira`: Tipo da carteira ('CNR' ou 'CSB')
- `tipo_data`: Tipo da data de vencimento

### Calculados Automaticamente
- `nosso_numero_completo`: Formato completo (13 dígitos + DV)
- `dv_nosso_numero`: Dígito verificador
- `barcode`: Código de barras (44 dígitos)
- `linha_digitavel`: Linha digitável formatada

## Estrutura do Nosso Número

O nosso número do HSBC tem 13 dígitos + DV:

```
NNNNNNNNNNNNN-D

Composição:
- 5 primeiros dígitos do código do cedente
- 5 dígitos sequenciais (nosso_numero)
- 2 dígitos do dia de vencimento
- 1 dígito verificador

Exemplo: 1234500001315-8
- 12345: Código cedente (5 primeiros)
- 00001: Sequencial
- 31: Dia do vencimento
- 5: Tipo de data
- 8: DV
```

## Formato do Código de Barras

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (399 = HSBC)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-26    | Código do cedente (7 dígitos)
27-39    | Nosso número completo (13 dígitos sem DV)
40-43    | Data juliana ou DDMM
44-44    | Tipo de data (2 ou 4)
```

## Tipo de Data

| Código | Descrição |
|--------|-----------|
| 4 | Data de vencimento (mais comum) |
| 2 | Data de processamento |

## Carteiras Disponíveis

| Carteira | Descrição | Registro |
|----------|-----------|----------|
| CNR | Cobrança Não Registrada | Não |
| CSB | Cobrança Sem Papel | Sim |

### CNR - Cobrança Não Registrada
- Não requer envio prévio ao banco
- Identificação pelo código de barras
- Ideal para volumes menores

### CSB - Cobrança Sem Papel
- Requer cadastro via arquivo CNAB
- Permite alterações e baixas
- Maior controle sobre títulos

## Validações

O sistema valida automaticamente:
- Tamanho do código do cedente (7 dígitos)
- Tamanho do nosso número sequencial (5 dígitos)
- Carteira válida (CNR ou CSB)
- Tipo de data válido (2 ou 4)
- Data de vencimento válida

## Formatos de Saída

### PDF Normal
```python
pdf = BoletoPDF('boleto-hsbc.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

### Múltiplos Boletos
```python
boletos = []
for i in range(1, 11):
    b = BoletoHsbc()
    # ... configuração ...
    b.nosso_numero = str(i).zfill(5)
    boletos.append(b)

pdf = BoletoPDF('boletos-hsbc.pdf')
for boleto in boletos:
    pdf.drawBoleto(boleto)
    pdf.nextPage()
pdf.save()
```

## Referências

- **Documentação oficial**:
  - `specs/HSBC/cnr240.pdf` - CNAB 240 Não Registrada
  - `specs/HSBC/cnr240-remessa.pdf` - Remessa CNAB 240
  - `specs/HSBC/cnrremes.pdf` - Remessa
  - `specs/HSBC/cnrbarra.pdf` - Código de Barras
  - `specs/HSBC/cnrretor.pdf` - Retorno
  - `specs/HSBC/cob240.pdf` - Cobrança 240
  - `specs/HSBC/cob400_jan.pdf` - Cobrança 400
  - `specs/HSBC/cobbarra.pdf` - Código de Barras Cobrança

- **Testes**:
  - `tests/test_banco_hsbc.py`
  - `tests/test_banco_hsbc_com_registro.py`

## Observações Importantes

1. **Código do Cedente**:
   - Fornecido pelo HSBC no cadastro
   - Tem 7 dígitos
   - Essencial para geração do nosso número

2. **Nosso Número Sequencial**:
   - Apenas 5 dígitos (00001 a 99999)
   - Limite de 99.999 títulos
   - Considere estratégia para volumes maiores

3. **Dia de Vencimento**:
   - Incluído automaticamente no nosso número
   - Extraído da data_vencimento
   - Formato DD (2 dígitos)

4. **Carteira CNR vs CSB**:
   - CNR: Sem registro, mais simples
   - CSB: Com registro, mais controle
   - Escolha conforme volume e necessidade

## Particularidades do HSBC

### Nosso Número Composto
- Diferente de outros bancos
- Inclui código cedente + sequencial + data
- Formato único do HSBC

### Agência Opcional
- Pode usar '0000' como agência
- Identificação principal pelo código cedente
- Simplifica cadastro

### Limite de Sequencial
- Apenas 5 dígitos = 99.999 títulos
- Planeje estratégia para volumes grandes
- Considere usar datas diferentes

## Dicas

1. **Cadastro**:
   - Obtenha código do cedente com o HSBC
   - Confirme carteira permitida
   - Valide se precisa de convênio

2. **Controle de Sequencial**:
   ```python
   # Exemplo de controle
   ultimo_nosso_numero = 0

   def proximo_nosso_numero():
       global ultimo_nosso_numero
       ultimo_nosso_numero += 1
       return str(ultimo_nosso_numero).zfill(5)
   ```

3. **Validação**:
   - Sempre valide o código de barras
   - Teste pagamento antes de produção
   - Confirme formato do nosso número

4. **Homologação**:
   - Solicite ambiente de testes ao HSBC
   - Teste ambas carteiras (CNR e CSB)
   - Valide integração CNAB para CSB

## Arquivos CNAB

### Para Carteira CSB

#### Remessa
- Layout CNAB 240 ou 400
- Envio de títulos para registro
- Alterações e baixas

#### Retorno
- Confirmações de registro
- Liquidações
- Rejeitados e erros

### Para Carteira CNR
- Não requer arquivo de remessa
- Pode usar retorno para controle de pagamentos

## Limite de Títulos

Com nosso número de 5 dígitos:
- **Máximo**: 99.999 títulos
- **Estratégias para mais volume**:
  1. Usar múltiplos códigos de cedente
  2. Reciclar números de títulos antigos
  3. Migrar para outro sistema

## Suporte

- **Gerente HSBC**: Questões contratuais
- **Suporte Técnico**: Integração e homologação
- **Documentação**: PDFs em specs/HSBC/

## Status do HSBC no Brasil

**IMPORTANTE**: O HSBC Brasil foi adquirido pelo Banco Bradesco em 2016.

- Títulos antigos ainda podem ser válidos
- Novas emissões podem não ser aceitas
- Verifique com o banco antes de usar
- Considere migrar para outro banco

## Migração

Se estiver migrando do HSBC:
1. Consulte seu gerente sobre destino
2. Planeje transição de títulos ativos
3. Atualize sistema para novo banco
4. Mantenha histórico HSBC para referência
