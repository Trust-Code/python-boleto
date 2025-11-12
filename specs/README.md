# Documentação Técnica dos Bancos

Esta pasta contém as especificações técnicas oficiais dos bancos para geração de boletos bancários.

## Visão Geral

O `python-boleto` implementa a geração de boletos bancários seguindo as especificações FEBRABAN e documentações específicas de cada instituição financeira. Esta documentação serve como referência para desenvolvedores que desejam entender ou contribuir com as implementações.

## Bancos Implementados

| Código | Banco | Classe | Documentação |
|--------|-------|--------|--------------|
| 001 | Banco do Brasil | `BoletoBB` | [Ver docs](BancoDoBrasil/) |
| 041 | Banrisul | `BoletoBanrisul` | Consultar documentação oficial |
| 237 | Bradesco | `BoletoBradesco` | [Ver docs](Bradesco/) |
| 104 | Caixa Econômica Federal | `BoletoCaixa` | [Ver docs](Caixa/) |
| 399 | HSBC | `BoletoHsbc` | [Ver docs](HSBC/) |
| 341 | Itaú | `BoletoItau` | [Ver docs](Itau/) |
| 356 | Banco Real | `BoletoReal` | [Ver docs](BancoReal/) |
| 033 | Santander | `BoletoSantander` | [Ver docs](Santander/) |
| 748 | Sicredi | `BoletoSicredi` | [Ver docs](Sicredi/) |
| 756 | Sicoob | `BoletoSicoob` | [Ver docs](Sicoob/) |
| 0851 | Cecred | `BoletoCecred` | Consultar documentação oficial |

## Estrutura da Documentação

Cada subpasta contém:

- **PDFs oficiais**: Especificações técnicas fornecidas pelos bancos
- **Layouts CNAB**: Formatos 240 e 400 posições para arquivos de remessa/retorno
- **Especificações de código de barras**: Regras para geração da linha digitável
- **Manuais de integração**: Documentação completa para desenvolvedores

## Padrões FEBRABAN

As implementações seguem os padrões definidos pela FEBRABAN (Federação Brasileira de Bancos):

- **Layout 240**: Padrão moderno para troca de arquivos
- **Layout 400**: Padrão legado ainda utilizado por alguns bancos
- **Código de Barras**: Padrão de 44 posições para identificação única

Documentação de referência disponível em: [Febraban/](Febraban/)

## Como Usar

### Exemplo Básico

```python
from pyboleto.bank.itau import BoletoItau
from pyboleto.pdf import BoletoPDF
import datetime

# Criar instância do boleto
boleto = BoletoItau()

# Dados do cedente (empresa)
boleto.cedente = 'Empresa ACME LTDA'
boleto.cedente_documento = '000.000.001-91'
boleto.cedente_endereco = 'Rua Acme, 123 - Centro - São Paulo/SP - CEP: 12345-678'
boleto.agencia_cedente = '0293'
boleto.conta_cedente = '01328'
boleto.conta_cedente_dv = '1'

# Dados do boleto
boleto.carteira = '109'
boleto.nosso_numero = '12345678'
boleto.numero_documento = '12345'
boleto.data_vencimento = datetime.date(2024, 12, 31)
boleto.data_documento = datetime.date(2024, 1, 1)
boleto.data_processamento = datetime.date(2024, 1, 1)
boleto.valor_documento = 100.00

# Dados do sacado (cliente)
boleto.sacado = [
    'João da Silva',
    'Rua Cliente, 456 - Bairro - Cidade/UF - CEP: 00000-000',
    'CPF: 123.456.789-00'
]

# Instruções e demonstrativo
boleto.instrucoes = [
    'Não receber após o vencimento',
    'Multa de 2% após o vencimento'
]
boleto.demonstrativo = [
    'Serviço de consultoria - R$ 100,00'
]

# Gerar PDF
pdf = BoletoPDF('boleto.pdf')
pdf.drawBoleto(boleto)
pdf.save()
```

### Exemplo com Múltiplos Boletos

```python
from pyboleto.pdf import BoletoPDF

boletos = []  # Lista de boletos configurados

pdf = BoletoPDF('boletos.pdf')
for b in boletos:
    pdf.drawBoleto(b)
    pdf.nextPage()
pdf.save()
```

### Formato Carnê (2 boletos por página)

```python
from pyboleto.pdf import BoletoPDF

boletos = []  # Lista de boletos (quantidade par)

pdf = BoletoPDF('carne.pdf', formato_carne=True)
for i in range(0, len(boletos), 2):
    pdf.drawBoletoCarneDuplo(boletos[i], boletos[i+1])
    pdf.nextPage()
pdf.save()
```

## Campos Comuns

Todos os boletos compartilham campos básicos:

### Dados do Cedente
- `cedente`: Nome da empresa/pessoa
- `cedente_documento`: CPF/CNPJ
- `cedente_endereco`: Endereço completo
- `agencia_cedente`: Agência bancária
- `conta_cedente`: Número da conta
- `conta_cedente_dv`: Dígito verificador (quando aplicável)

### Dados do Boleto
- `carteira`: Tipo de carteira de cobrança
- `nosso_numero`: Identificador único do banco
- `numero_documento`: Número do documento/pedido
- `data_vencimento`: Data de vencimento (datetime.date)
- `data_documento`: Data de emissão (datetime.date)
- `data_processamento`: Data de processamento (datetime.date)
- `valor_documento`: Valor em decimal (ex: 100.00)
- `especie_documento`: Tipo do documento (DM, NP, etc)

### Dados do Sacado
- `sacado`: Lista com [nome, endereço, documento]

### Informações Adicionais
- `instrucoes`: Lista de instruções ao caixa
- `demonstrativo`: Lista de itens/serviços

### Valores e Taxas (quando aplicável)
- `valor_desconto`: Valor de desconto
- `valor_multa`: Valor da multa
- `valor_juros`: Valor de juros
- `percentual_juros`: Percentual de juros ao mês
- `percentual_multa`: Percentual de multa

## Validações

O sistema valida automaticamente:

- Datas não podem ser nulas
- Tipos de desconto devem ser válidos ('valor' ou 'percentual')
- Tipos de multa devem ser válidos ('valor' ou 'percentual')
- Tipos de juros devem ser válidos ('valor' ou 'percentual')

## Gerando Código de Barras e Linha Digitável

Cada boleto gera automaticamente:

```python
# Código de barras (44 dígitos)
codigo_barras = boleto.barcode

# Linha digitável (formatada para digitação)
linha_digitavel = boleto.linha_digitavel
```

## Formatos de Saída

### PDF
- **Normal**: Uma página por boleto (A4)
- **Carnê**: Dois boletos por página (A4)

### HTML
```python
from pyboleto.html import BoletoHTML

html = BoletoHTML()
html_string = html.render(boleto)
```

## Contribuindo

Ao adicionar suporte a um novo banco ou atualizar implementações existentes:

1. Adicione as especificações oficiais nesta pasta
2. Crie uma subpasta com o nome do banco
3. Documente particularidades do banco
4. Adicione testes unitários
5. Atualize esta documentação

## Referências

- [FEBRABAN - Padrões de Arquivos](Febraban/)
- [Exemplos de uso](../bin/pdf_pyboleto_sample.py)
- [Testes unitários](../tests/)

## Avisos Importantes

- Sempre teste com dados reais em ambiente homologação do banco
- Valide os códigos de barras com o banco antes de produção
- Mantenha as especificações atualizadas conforme mudanças dos bancos
- Alguns bancos requerem cadastro prévio de carteiras

## Suporte

Para problemas específicos de um banco, consulte:
1. A documentação oficial na pasta do banco
2. Os testes unitários em `tests/test_banco_*.py`
3. Os exemplos em `bin/`

## Licença

As especificações técnicas são propriedade dos respectivos bancos.
O código de implementação segue a licença do projeto python-boleto.
