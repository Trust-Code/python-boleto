# Sicredi - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 748
- **Nome**: Banco Cooperativo Sicredi S.A.
- **Classe**: `BoletoSicredi`

## Características

O Sicredi (Sistema de Crédito Cooperativo) possui características específicas do sistema cooperativista:

- **Carteiras suportadas**: A (Simples)
- **Formato do nosso número**: 5 dígitos (código cooperativa) + 2 dígitos (ano) + 5 dígitos (byte) + 5 dígitos (sequencial) + DV
- **Posto**: Código do posto de atendimento (2 dígitos)
- **Byte de Geração**: Identificador único (2 dígitos)

## Estrutura do Nosso Número

O nosso número do Sicredi tem formato especial:

```
AABYYBNNNNN-D

AA    = Código da cooperativa (2 dígitos)
B     = Posto (1 dígito)
YY    = Ano atual (2 dígitos)
B     = Byte de geração (1 dígito)
NNNNN = Número sequencial (5 dígitos)
D     = Dígito verificador
```

Exemplo: `03219100015-8`
- 03: Cooperativa
- 2: Posto
- 19: Ano (2019)
- 1: Byte
- 00015: Sequencial
- 8: DV

## Exemplo de Uso

```python
from pyboleto.bank.sicredi import BoletoSicredi
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto
boleto = BoletoSicredi()

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados da cooperativa
boleto.agencia_cedente = '0123'  # Código da cooperativa (4 dígitos)
boleto.conta_cedente = '12345'   # Código do beneficiário (5 dígitos)
boleto.posto = '02'              # Código do posto (2 dígitos)
boleto.byte_nosso_numero = '1'   # Byte de geração (1 dígito)

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 350.00

# Nosso número sequencial (5 dígitos)
boleto.nosso_numero = '00015'
boleto.numero_documento = '15'

# Carteira
boleto.carteira = 'A'

# Dados do sacado
boleto.sacado = [
    'João da Silva',
    'Rua Cliente, 456 - Bairro - Cidade/UF - CEP: 12345-678',
    'CPF: 123.456.789-00'
]

# Instruções
boleto.instrucoes = [
    'Não receber após 30 dias do vencimento',
    'Multa de 2% após vencimento',
    'Juros de 0,033% ao dia'
]

# Demonstrativo
boleto.demonstrativo = [
    'Mensalidade referente ao período 01/2024',
    'Total: R$ 350,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-sicredi.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Campos Específicos

### Obrigatórios
- `agencia_cedente`: Código da cooperativa (4 dígitos)
- `conta_cedente`: Código do beneficiário (5 dígitos)
- `posto`: Código do posto de atendimento (2 dígitos)
- `byte_nosso_numero`: Byte de geração (1 dígito)
- `nosso_numero`: Número sequencial (5 dígitos)
- `carteira`: Tipo da carteira (geralmente 'A')

### Calculados Automaticamente
- `dv_nosso_numero`: Dígito verificador do nosso número
- `nosso_numero_completo`: Formato completo AABYYBNNNNN-D
- `barcode`: Código de barras (44 dígitos)
- `linha_digitavel`: Linha digitável formatada

## Formato do Código de Barras

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (748)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-20    | Carteira (A=1, B=2, C=3)
21-21    | Constante 1
22-30    | Nosso número (9 dígitos sem DV)
31-34    | Código da cooperativa
35-36    | Posto
37-41    | Código do beneficiário
42-43    | Constante 10
44-44    | Tipo de cobrança (1=Com registro)
```

## Formato da Linha Digitável

Exemplo: `74891.11037 21910.001529 12340.210017 X YYYYYYZZZZZZZZ`

```
Campo 1: 74891.11037
  - 748: Código do banco
  - 9: Código da moeda
  - 1: Carteira (A=1)
  - 1: Constante
  - 037: Início do nosso número
  - 7: DV do campo 1

Campo 2: 21910.001529
  - 219: Resto do nosso número
  - 10: Byte + parte sequencial
  - 00152: Resto do sequencial
  - 9: DV do campo 2

Campo 3: 12340.210017
  - 1234: Cooperativa
  - 02: Posto
  - 10015: Beneficiário
  - 7: DV do campo 3

Campo 4: X
  - DV geral do código de barras

Campo 5: YYYYYYZZZZZZZZ
  - YYYYYY: Fator de vencimento
  - ZZZZZZZZ: Valor do documento
```

## Carteiras Disponíveis

| Carteira | Código | Descrição |
|----------|--------|-----------|
| A | 1 | Simples - Com Registro |
| B | 2 | Vinculada |
| C | 3 | Caucionada |

**Nota**: A carteira A é a mais utilizada para cobrança simples.

## Validações

O sistema valida automaticamente:
- Tamanho da cooperativa (4 dígitos)
- Tamanho do posto (2 dígitos)
- Tamanho do código do beneficiário (5 dígitos)
- Tamanho do nosso número sequencial (5 dígitos)
- Byte de geração válido
- Carteira válida

## Formatos de Saída

### PDF Normal
```python
pdf = BoletoPDF('boleto-sicredi.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

### Múltiplos Boletos
```python
boletos = []
for i in range(1, 13):  # 12 boletos
    b = BoletoSicredi()
    # ... configuração comum ...
    b.nosso_numero = str(i).zfill(5)  # '00001', '00002', etc
    b.numero_documento = str(i)
    boletos.append(b)

pdf = BoletoPDF('boletos-sicredi.pdf')
for boleto in boletos:
    pdf.drawBoleto(boleto)
    pdf.nextPage()
pdf.save()
```

## Referências

- **Documentação oficial**:
  - `specs/Sicredi/manual-cnab-240.pdf`
  - `specs/Sicredi/manual-cnab-400.pdf`

- **Testes**: `tests/test_banco_sicredi.py`

## Observações Importantes

1. **Cooperativa**:
   - Sicredi é formado por cooperativas autônomas
   - Cada cooperativa tem seu código
   - Verifique o código com sua cooperativa

2. **Posto**:
   - Identifica o posto de atendimento
   - Fornecido pela cooperativa
   - Geralmente 2 dígitos (ex: 02, 03)

3. **Byte de Geração**:
   - Identificador adicional de controle
   - Geralmente 1 ou 2
   - Consulte sua cooperativa

4. **Nosso Número**:
   - Formato especial AABYYBNNNNN-D
   - Ano atual inserido automaticamente
   - Sequencial de apenas 5 dígitos

## Particularidades do Sicredi

### Estrutura Cooperativista
- Sistema descentralizado
- Cada cooperativa tem autonomia
- Regras podem variar regionalmente

### Nosso Número Composto
- Diferente de outros bancos
- Inclui ano, posto e byte
- Limite de 99.999 títulos por ano/posto/byte

### Integração CNAB
- Suporta layouts 240 e 400
- Remessa obrigatória para registro
- Retorno informa liquidações

## Dicas

1. **Cadastro**:
   - Obtenha código do beneficiário com a cooperativa
   - Confirme código do posto correto
   - Valide byte de geração permitido

2. **Controle de Sequencial**:
   - Reinicia a cada ano
   - Use controle por cooperativa/posto/byte
   - Documente último número usado

3. **Ano Automático**:
   - Sistema insere ano atual
   - Considere na renovação de títulos
   - Planeje troca de ano

4. **Homologação**:
   - Teste com cooperativa local
   - Valide formato do nosso número
   - Confirme integração CNAB

## Exemplo de Controle de Sequencial

```python
# Sugestão de controle em banco de dados
class ControleNossoNumero:
    def __init__(self, cooperativa, posto, byte_geracao):
        self.cooperativa = cooperativa
        self.posto = posto
        self.byte_geracao = byte_geracao
        self.ano_atual = datetime.date.today().year

    def proximo_numero(self):
        # Busca último número do ano atual
        # Incrementa e retorna
        # Formato: '00001', '00002', etc
        pass
```

## Arquivos CNAB

### Remessa - CNAB 240
```
- Layout moderno
- Segmentos específicos Sicredi
- Arquivo de envio de títulos
```

### Remessa - CNAB 400
```
- Layout legado
- Ainda amplamente utilizado
- Compatibilidade maior
```

### Retorno
```
- Confirmações de registro
- Liquidações e baixas
- Alterações processadas
```

## Suporte

- **Cooperativa Local**: Primeiro ponto de contato
- **Central Sicredi**: Questões técnicas
- **Documentação**: Manuais CNAB em specs/Sicredi/

## Limite de Títulos

Com nosso número de 5 dígitos:
- **Máximo por ano/posto/byte**: 99.999 títulos
- **Solução para volumes maiores**: Use bytes diferentes
- **Planejamento**: Monitore uso do sequencial

## Renovação Anual

Atenção na virada do ano:
1. Sequencial reinicia em 00001
2. Ano no nosso número muda automaticamente
3. Títulos do ano anterior ainda podem ser pagos
4. Mantenha controle separado por ano
