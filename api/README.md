# API Flask para Geração de Boletos

API RESTful robusta e leve para geração de boletos bancários usando o pyboleto.

## Características

- ✅ Suporte a 11 bancos diferentes
- ✅ Geração de boletos em PDF, HTML ou JSON
- ✅ API RESTful com endpoints claros
- ✅ CORS habilitado para integração com frontends
- ✅ Validação de dados de entrada
- ✅ Respostas em JSON estruturadas

## Bancos Suportados

| Código | Banco |
|--------|-------|
| 001 | Banco do Brasil |
| 041 | Banrisul |
| 237 | Bradesco |
| 104 | Caixa Econômica Federal |
| 104-sigcb | Caixa Econômica Federal SIGCB |
| 399 | HSBC |
| 341 | Itaú |
| 033 | Santander |
| 756 | Sicoob |
| 748 | Sicredi |
| 085 | Cecred |

## Instalação

```bash
# Instalar dependências do pyboleto
pip install -r ../requirements.txt

# Instalar dependências da API
pip install -r requirements.txt
```

## Executar a API

```bash
python app.py
```

A API estará disponível em `http://localhost:5000`

## Endpoints

### 1. Health Check
```
GET /api/health
```

**Resposta:**
```json
{
  "status": "ok",
  "message": "API de boletos funcionando"
}
```

### 2. Listar Bancos Disponíveis
```
GET /api/bancos
```

**Resposta:**
```json
{
  "bancos": [
    {
      "codigo": "001",
      "nome": "Banco do Brasil"
    },
    ...
  ]
}
```

### 3. Gerar Boleto (JSON + PDF/HTML opcional)
```
POST /api/boleto/gerar
Content-Type: application/json
```

**Corpo da Requisição:**
```json
{
  "codigo_banco": "237",
  "formato": "json",

  "cedente": "Empresa ACME LTDA",
  "cedente_documento": "12.345.678/0001-00",
  "cedente_endereco": "Rua Exemplo, 123 - São Paulo/SP",
  "agencia_cedente": "1234",
  "conta_cedente": "56789-0",

  "sacado": "João da Silva",
  "sacado_documento": "123.456.789-00",
  "sacado_endereco": "Rua do Cliente, 456",
  "sacado_cidade": "São Paulo",
  "sacado_uf": "SP",
  "sacado_cep": "01234-567",

  "numero_documento": "12345",
  "nosso_numero": "98765",
  "valor_documento": 150.00,
  "data_vencimento": "2025-12-31",
  "data_documento": "2025-11-11",
  "data_processamento": "2025-11-11",

  "carteira": "06",
  "especie": "R$",
  "especie_documento": "DM",
  "aceite": "N",
  "local_pagamento": "Pagável em qualquer banco até o vencimento",

  "instrucoes": [
    "Não receber após o vencimento",
    "Multa de 2% após o vencimento"
  ],
  "demonstrativo": [
    "Pagamento de serviços",
    "Referente ao contrato 12345"
  ]
}
```

**Parâmetro `formato`:**
- `"json"` (padrão): Retorna apenas dados em JSON
- `"pdf"`: Retorna JSON + PDF em base64
- `"html"`: Retorna JSON + HTML
- `"ambos"`: Retorna JSON + PDF base64 + HTML

**Resposta (formato="json"):**
```json
{
  "sucesso": true,
  "dados": {
    "codigo_banco": "237",
    "nome_banco": "Bradesco",
    "linha_digitavel": "23790.00009 12345.678901 23456.789012 3 12340000015000",
    "codigo_barras": "23793123400000150000000123456789012345678901",
    "nosso_numero": "98765",
    "nosso_numero_formatado": "06/98765-0",
    "numero_documento": "12345",
    "valor_documento": "150.00",
    "cedente": "Empresa ACME LTDA",
    "cedente_documento": "12.345.678/0001-00",
    "sacado": "João da Silva",
    "sacado_documento": "123.456.789-00",
    "data_vencimento": "2025-12-31",
    "data_documento": "2025-11-11",
    "carteira": "06",
    ...
  }
}
```

**Resposta (formato="pdf"):**
```json
{
  "sucesso": true,
  "dados": { ... },
  "pdf_base64": "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PC9UeXBlL..."
}
```

### 4. Gerar Boleto em PDF
```
POST /api/boleto/pdf
Content-Type: application/json
```

**Corpo da Requisição:** Mesmo formato do endpoint `/api/boleto/gerar` (sem o campo `formato`)

**Resposta:** Arquivo PDF para download

### 5. Gerar Boleto em HTML
```
POST /api/boleto/html
Content-Type: application/json
```

**Corpo da Requisição:** Mesmo formato do endpoint `/api/boleto/gerar` (sem o campo `formato`)

**Resposta:** HTML renderizável do boleto

## Exemplos de Uso

### cURL

```bash
# Gerar boleto em JSON
curl -X POST http://localhost:5000/api/boleto/gerar \
  -H "Content-Type: application/json" \
  -d '{
    "codigo_banco": "237",
    "cedente": "Empresa ACME LTDA",
    "cedente_documento": "12.345.678/0001-00",
    "agencia_cedente": "1234",
    "conta_cedente": "56789-0",
    "sacado": "João da Silva",
    "sacado_documento": "123.456.789-00",
    "numero_documento": "12345",
    "nosso_numero": "98765",
    "valor_documento": 150.00,
    "data_vencimento": "2025-12-31",
    "carteira": "06"
  }'

# Baixar boleto em PDF
curl -X POST http://localhost:5000/api/boleto/pdf \
  -H "Content-Type: application/json" \
  -d '{ ... }' \
  --output boleto.pdf
```

### Python

```python
import requests

url = "http://localhost:5000/api/boleto/gerar"

dados = {
    "codigo_banco": "237",
    "formato": "pdf",
    "cedente": "Empresa ACME LTDA",
    "cedente_documento": "12.345.678/0001-00",
    "agencia_cedente": "1234",
    "conta_cedente": "56789-0",
    "sacado": "João da Silva",
    "sacado_documento": "123.456.789-00",
    "numero_documento": "12345",
    "nosso_numero": "98765",
    "valor_documento": 150.00,
    "data_vencimento": "2025-12-31",
    "carteira": "06"
}

response = requests.post(url, json=dados)
result = response.json()

# Salvar PDF
if "pdf_base64" in result:
    import base64
    pdf_data = base64.b64decode(result["pdf_base64"])
    with open("boleto.pdf", "wb") as f:
        f.write(pdf_data)

print(result["dados"]["linha_digitavel"])
```

### JavaScript (Fetch API)

```javascript
const dados = {
  codigo_banco: "237",
  formato: "json",
  cedente: "Empresa ACME LTDA",
  cedente_documento: "12.345.678/0001-00",
  agencia_cedente: "1234",
  conta_cedente: "56789-0",
  sacado: "João da Silva",
  sacado_documento: "123.456.789-00",
  numero_documento: "12345",
  nosso_numero: "98765",
  valor_documento: 150.00,
  data_vencimento: "2025-12-31",
  carteira: "06"
};

fetch("http://localhost:5000/api/boleto/gerar", {
  method: "POST",
  headers: {
    "Content-Type": "application/json"
  },
  body: JSON.stringify(dados)
})
  .then(response => response.json())
  .then(data => {
    console.log("Linha digitável:", data.dados.linha_digitavel);
    console.log("Código de barras:", data.dados.codigo_barras);
  });
```

## Campos Obrigatórios por Banco

### Todos os Bancos
- `codigo_banco`
- `cedente`
- `agencia_cedente`
- `conta_cedente`
- `sacado`
- `numero_documento`
- `nosso_numero`
- `valor_documento`
- `data_vencimento`

### Campos Específicos

**Banco do Brasil (001):**
- `convenio`

**Bradesco (237):**
- `carteira`

**Caixa (104):**
- `carteira`

**Itaú (341):**
- `carteira`

**Sicoob (756):**
- `modalidade`
- `convenio`

**Sicredi (748):**
- `posto`
- `byte_idt`

## Tratamento de Erros

A API retorna erros no formato:

```json
{
  "erro": "Mensagem de erro descritiva"
}
```

Códigos HTTP:
- `200`: Sucesso
- `400`: Dados inválidos
- `404`: Endpoint não encontrado
- `500`: Erro interno do servidor

## Formatos de Data Aceitos

- `YYYY-MM-DD` (ISO 8601): `"2025-12-31"`
- `DD/MM/YYYY` (BR): `"31/12/2025"`

## Segurança

⚠️ **Importante:** Esta API não inclui autenticação. Para uso em produção:

1. Adicione autenticação (JWT, API Keys, etc.)
2. Configure rate limiting
3. Use HTTPS
4. Valide e sanitize todos os inputs
5. Configure CORS adequadamente
6. Adicione logging de requisições

## Deploy

### Docker (Recomendado)

Crie um `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY ../requirements.txt requirements-pyboleto.txt
COPY requirements.txt .

RUN pip install -r requirements-pyboleto.txt && \
    pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

### Gunicorn (Produção)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Licença

Este projeto utiliza o pyboleto e segue a mesma licença.

## Suporte

Para reportar problemas ou solicitar features, abra uma issue no repositório.
