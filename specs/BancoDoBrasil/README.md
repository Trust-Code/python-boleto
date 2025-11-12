# Banco do Brasil - Documentação de Geração de Boletos

## Informações do Banco

- **Código**: 001
- **Nome**: Banco do Brasil S.A.
- **Classe**: `BoletoBB`

## Características

O Banco do Brasil utiliza sistema de convênio com as seguintes características:

- **Convênios**: 4, 6, 7 ou 8 dígitos
- **Carteiras suportadas**: 11, 12, 15, 17, 18, 31, 51
- **Formato do nosso número**: Varia conforme o tamanho do convênio
- **CNAB**: Suporta formatos 240 e 400 posições

## Tipos de Convênio

### Convênio de 4 dígitos
- **Nosso Número**: 7 dígitos
- **Formato**: CCCCCCCNNNNNNN
  - CCCCCCC: 7 dígitos do convênio + nosso número
  - NNNNNNN: 7 dígitos do nosso número

### Convênio de 6 dígitos
- **Nosso Número**: 5 dígitos
- **Formato**: CCCCCCNNNNN
  - CCCCCC: 6 dígitos do convênio
  - NNNNN: 5 dígitos do nosso número

### Convênio de 7 dígitos
- **Nosso Número**: 10 dígitos
- **Formato**: CCCCCCCNNNNNNNNNN
  - CCCCCCC: 7 dígitos do convênio
  - NNNNNNNNNN: 10 dígitos do nosso número

### Convênio de 8 dígitos (mais moderno)
- **Nosso Número**: 9 dígitos
- **Formato**: CCCCCCCCNNNNNNNNN
  - CCCCCCCC: 8 dígitos do convênio
  - NNNNNNNNN: 9 dígitos do nosso número

## Exemplo de Uso - Convênio 7 dígitos

```python
from pyboleto.bank.bancodobrasil import BoletoBB
from pyboleto.pdf import BoletoPDF
import datetime

# Criar boleto - Convênio 7 dígitos, Nosso Número 2 dígitos
boleto = BoletoBB(7, 2)

# Dados do convênio
boleto.convenio = '7777777'
boleto.carteira = '18'

# Dados do cedente
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '12.345.678/0001-90'
boleto.cedente_endereco = 'Rua Exemplo, 123 - Centro - São Paulo/SP - CEP: 01234-567'

# Dados bancários
boleto.agencia_cedente = '9999'
boleto.conta_cedente = '99999'

# Dados do título
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 255.00

# Nosso número e número do documento
boleto.nosso_numero = '87654'
boleto.numero_documento = '27.030195.10'

# Espécie do documento
boleto.especie_documento = 'DM'  # Duplicata Mercantil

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
    'Serviço prestado - R$ 255,00',
    'Total: R$ 255,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto-bb.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

## Exemplo - Convênio 6 dígitos

```python
# Convênio 6 dígitos, Nosso Número 5 dígitos
boleto = BoletoBB(6, 5)
boleto.convenio = '123456'
boleto.nosso_numero = '12345'
# ... resto da configuração
```

## Campos Específicos

### Obrigatórios
- `convenio`: Número do convênio (4, 6, 7 ou 8 dígitos)
- `carteira`: Código da carteira
- `agencia_cedente`: Agência sem dígito
- `conta_cedente`: Conta sem dígito
- `nosso_numero`: Número sequencial (tamanho varia conforme convênio)
- `especie_documento`: Tipo do documento

### Calculados Automaticamente
- `dv_nosso_numero`: Dígito verificador do nosso número
- `barcode`: Código de barras (44 dígitos)
- `linha_digitavel`: Linha digitável formatada

## Formato do Código de Barras

```
Posição  | Conteúdo
---------|----------------------------------------------------------
01-03    | Código do banco (001)
04-04    | Código da moeda (9)
05-05    | Dígito verificador do código de barras
06-09    | Fator de vencimento
10-19    | Valor do documento
20-44    | Campo livre (varia conforme convênio)
```

### Campo Livre - Convênio 7 dígitos
```
20-25    | Zeros
26-31    | Agência (sem DV)
32-39    | Conta (sem DV)
40-41    | Carteira
```

## Carteiras Disponíveis

| Carteira | Descrição | Características |
|----------|-----------|-----------------|
| 11 | Simples | Com registro |
| 12 | Indexada | Com registro |
| 15 | Prêmio | Com registro |
| 17 | Direta | Com registro |
| 18 | Rápida | Com registro - Mais usada |
| 31 | Caução | Com registro |
| 51 | Descontada | Com registro |

**Nota**: A carteira 18 é a mais utilizada para cobrança simples.

## Espécies de Documento

| Código | Descrição |
|--------|-----------|
| DM | Duplicata Mercantil |
| NP | Nota Promissória |
| NS | Nota de Seguro |
| RC | Recibo |
| DS | Duplicata de Serviço |
| LC | Letra de Câmbio |

## Validações

O sistema valida automaticamente:
- Tamanho do convênio (4, 6, 7 ou 8 dígitos)
- Tamanho do nosso número conforme convênio
- Carteira válida
- Espécie de documento válida
- Formato da agência e conta

## Formatos de Saída

### PDF Normal
```python
pdf = BoletoPDF('boleto-bb.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

### Múltiplos Boletos
```python
lista_boletos = [boleto1, boleto2, boleto3]

pdf = BoletoPDF('boletos-bb.pdf')
for b in lista_boletos:
    pdf.drawBoleto(b)
    pdf.nextPage()
pdf.save()
```

## Referências

- **Documentação oficial**:
  - `specs/BancoDoBrasil/Doc5175Bloqueto.pdf`

- **Testes**: `tests/test_banco_do_brasil.py`
- **Exemplo**: `bin/pdf_pyboleto_sample.py` (função `print_bb`)

## Observações Importantes

1. **Convênio**:
   - Fornecido pelo Banco do Brasil no cadastro
   - Determina o formato do nosso número
   - Não pode ser alterado após cadastro

2. **Nosso Número**:
   - Tamanho varia conforme convênio
   - Deve ser sequencial e único
   - Controlado pelo sistema do beneficiário

3. **Carteira 18**:
   - Mais comum para cobrança simples
   - Requer envio prévio via CNAB
   - Permite alterações até vencimento

4. **Homologação**:
   - Solicite acesso ao ambiente de testes
   - Valide todos os formatos de convênio
   - Teste integração CNAB completa

## Particularidades

### Convênios Antigos (4 e 6 dígitos)
- Ainda em uso, mas não mais emitidos
- Limitações no tamanho do nosso número
- Considere migrar para convênio 7 ou 8 dígitos

### Convênios Modernos (7 e 8 dígitos)
- Maior flexibilidade
- Nosso número mais longo
- Recursos adicionais disponíveis

## Dicas

1. **Escolha do Convênio**:
   - Convênio 7 dígitos: Ideal para maioria dos casos
   - Convênio 8 dígitos: Para grandes volumes
   - Consulte o gerente BB para migração

2. **Controle do Nosso Número**:
   - Use banco de dados para controlar sequência
   - Não reutilize números
   - Mantenha margem de segurança

3. **Integração CNAB**:
   - Implemente remessa e retorno
   - Automatize processamento de retorno
   - Monitore rejeitados e confirmações

4. **Testes**:
   - Use ambiente de homologação
   - Teste todos os tipos de baixa
   - Valide alterações de vencimento

## Arquivos CNAB

### Remessa
- Envio de títulos para cobrança
- Alterações e baixas
- Formato 240 ou 400 posições

### Retorno
- Confirmações de registro
- Liquidações
- Rejeitados e erros

## Suporte

- **Gerente de Conta**: Para questões contratuais
- **Suporte Técnico BB**: Para questões de integração
- **Documentação**: Sempre consulte a versão mais recente

## Migração de Convênio

Se precisar migrar de um convênio antigo para novo:

1. Solicite novo convênio ao gerente
2. Mantenha convênio antigo ativo durante transição
3. Migre títulos gradualmente
4. Atualize sistema para novo formato
5. Homologue completamente antes de produção
