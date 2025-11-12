# 🧪 Guia Completo de Testes Postman - API Boletos Sicoob

## 📋 Índice
1. [Pré-requisitos](#pré-requisitos)
2. [Como Importar no Postman](#como-importar-no-postman)
3. [Endpoints Disponíveis](#endpoints-disponíveis)
4. [Exemplos de Testes](#exemplos-de-testes)
5. [Campos Obrigatórios vs Opcionais](#campos-obrigatórios-vs-opcionais)
6. [Decodificando PDF Base64](#decodificando-pdf-base64)
7. [Troubleshooting](#troubleshooting)

---

## 🔧 Pré-requisitos

### 1. Iniciar a API Flask

```bash
cd /home/user/python-boleto
python api/app.py
```

A API estará disponível em: **http://localhost:5000**

### 2. Verificar se está funcionando

Abra o navegador ou use curl:
```bash
curl http://localhost:5000/api/health
```

Resposta esperada:
```json
{
  "status": "ok",
  "message": "API de boletos funcionando"
}
```

---

## 📥 Como Importar no Postman

### Opção 1: Importar Collection Completa

1. Abra o Postman
2. Clique em **"Import"** (canto superior esquerdo)
3. Selecione o arquivo: `postman_sicoob_examples.json`
4. Clique em **"Import"**
5. A collection "API Boletos Sicoob" aparecerá na sidebar

### Opção 2: Criar Requisição Manual

1. Novo request → **POST**
2. URL: `http://localhost:5000/api/boleto/gerar`
3. Headers:
   - Key: `Content-Type`
   - Value: `application/json`
4. Body → **raw** → **JSON**
5. Cole um dos exemplos JSON abaixo

---

## 🌐 Endpoints Disponíveis

| Método | Endpoint | Descrição | Retorno |
|--------|----------|-----------|---------|
| GET | `/api/health` | Health check | Status da API |
| GET | `/api/bancos` | Lista bancos | Array com bancos |
| POST | `/api/boleto/gerar` | Gera boleto | JSON + PDF/HTML (conforme formato) |
| POST | `/api/boleto/pdf` | Gera PDF direto | Arquivo PDF |
| POST | `/api/boleto/html` | Gera HTML direto | HTML renderizável |

---

## 🧪 Exemplos de Testes

### 1️⃣ Teste Básico - Apenas JSON

**Endpoint:** `POST /api/boleto/gerar`

```json
{
  "codigo_banco": "756",
  "formato": "json",

  "cedente": "Empresa Teste LTDA",
  "cedente_documento": "11.222.333/0001-81",
  "agencia_cedente": "3175",
  "conta_cedente": "1063679",
  "codigo_beneficiario": "559610",
  "carteira": "1",

  "sacado": "Cliente Teste",

  "numero_documento": "123",
  "nosso_numero": "140",
  "valor_documento": 100.00,
  "data_vencimento": "2025-12-31"
}
```

**Resposta Esperada:**
```json
{
  "sucesso": true,
  "dados": {
    "codigo_banco": "756",
    "linha_digitavel": "75691.31753 01055.961005 00014.080015 2 13180000010000",
    "codigo_barras": "75692131800000100003175310105596100001408001",
    "nosso_numero": "140",
    "nosso_numero_formatado": "140-8",
    "valor_documento": "100.00",
    "data_vencimento": "2025-12-31",
    ...
  }
}
```

---

### 2️⃣ Gerar Boleto com PDF (Base64)

**Endpoint:** `POST /api/boleto/gerar`

```json
{
  "codigo_banco": "756",
  "formato": "pdf",

  "cedente": "Escola Exemplo LTDA",
  "cedente_documento": "11.222.333/0001-81",
  "cedente_endereco": "Rua das Escolas, 100 - Centro",
  "agencia_cedente": "3175",
  "conta_cedente": "1063679",
  "codigo_beneficiario": "559610",
  "carteira": "1",

  "sacado": ["Cliente Teste", "Rua Exemplo, 123"],

  "numero_documento": "124",
  "nosso_numero": "141",
  "valor_documento": 250.00,
  "data_vencimento": "2025-12-31"
}
```

**Resposta Esperada:**
```json
{
  "sucesso": true,
  "dados": { ... },
  "pdf_base64": "JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PC9UeXBlL0NhdGFsb2cvUGFnZXM..."
}
```

**💡 Para decodificar o PDF:** Veja seção [Decodificando PDF Base64](#decodificando-pdf-base64)

---

### 3️⃣ Gerar Boleto com HTML

**Endpoint:** `POST /api/boleto/gerar`

```json
{
  "codigo_banco": "756",
  "formato": "html",

  "cedente": "Empresa Teste LTDA",
  "cedente_documento": "11.222.333/0001-81",
  "agencia_cedente": "3175",
  "conta_cedente": "1063679",
  "codigo_beneficiario": "559610",
  "carteira": "1",

  "sacado": "Cliente Teste",

  "numero_documento": "125",
  "nosso_numero": "142",
  "valor_documento": 350.00,
  "data_vencimento": "2025-12-31"
}
```

**Resposta:** JSON + campo `html` com código HTML completo do boleto

**💡 Como visualizar:**
1. Copie o conteúdo do campo `html`
2. Salve em arquivo `boleto.html`
3. Abra no navegador

---

### 4️⃣ Download Direto de PDF

**Endpoint:** `POST /api/boleto/pdf`

```json
{
  "codigo_banco": "756",

  "cedente": "Empresa Teste LTDA",
  "cedente_documento": "11.222.333/0001-81",
  "agencia_cedente": "3175",
  "conta_cedente": "1063679",
  "codigo_beneficiario": "559610",
  "carteira": "1",

  "sacado": "Cliente Teste",

  "numero_documento": "126",
  "nosso_numero": "143",
  "valor_documento": 450.00,
  "data_vencimento": "2025-12-31"
}
```

**No Postman:**
1. Clique em **Send and Download**
2. O PDF será baixado automaticamente como `boleto.pdf`

---

### 5️⃣ Download Direto de HTML

**Endpoint:** `POST /api/boleto/html`

Mesmo payload do exemplo anterior, mas retorna HTML diretamente (não JSON).

**No Postman:**
- Visualize na aba **Preview** para ver o boleto renderizado
- Ou salve como `.html` usando **Save Response**

---

### 6️⃣ Boleto Completo com Desconto e Multa

**Endpoint:** `POST /api/boleto/gerar`

```json
{
  "codigo_banco": "756",
  "formato": "pdf",

  "cedente": "Academia Exemplo LTDA",
  "cedente_documento": "22.333.444/0001-55",
  "cedente_endereco": "Av. Fitness, 500 - Centro - BH/MG - CEP: 30100-000",
  "agencia_cedente": "3175",
  "conta_cedente": "1063679",
  "codigo_beneficiario": "559610",
  "carteira": "1",

  "sacado": [
    "Carlos Alberto Santos - CPF: 333.444.555-66",
    "Rua dos Esportes, 200 - Savassi",
    "Belo Horizonte - MG - CEP: 30140-000"
  ],
  "sacado_documento": "333.444.555-66",
  "sacado_endereco": ["Rua dos Esportes, 200", "Savassi"],
  "sacado_cidade": "Belo Horizonte",
  "sacado_uf": "MG",
  "sacado_cep": "30140-000",

  "numero_documento": "MENS-2025-11",
  "nosso_numero": "250",
  "valor_documento": 150.00,
  "data_vencimento": "2025-11-30",
  "data_documento": "2025-11-12",
  "data_processamento": "2025-11-12",

  "instrucoes": [
    "DESCONTO DE R$ 15,00 SE PAGO ATÉ 25/11/2025",
    "APÓS VENCIMENTO COBRAR MULTA DE 2% (R$ 3,00)",
    "APÓS VENCIMENTO COBRAR JUROS DE 0,033% AO DIA (R$ 0,05/dia)",
    "Referente a: Mensalidade Novembro/2025"
  ],

  "demonstrativo": [
    "MENSALIDADE NOVEMBRO/2025",
    "Plano: Gold",
    "Aluno: Carlos Alberto Santos",
    "Valor: R$ 150,00",
    "Desconto antecipação (até 25/11): R$ 15,00"
  ]
}
```

---

## 📋 Campos Obrigatórios vs Opcionais

### ✅ Campos OBRIGATÓRIOS para Sicoob (756)

| Campo | Tipo | Exemplo | Descrição |
|-------|------|---------|-----------|
| `codigo_banco` | String | `"756"` | Código do Sicoob |
| `cedente` | String | `"Empresa LTDA"` | Nome do beneficiário |
| `cedente_documento` | String | `"11.222.333/0001-81"` | CNPJ/CPF formatado |
| `agencia_cedente` | String | `"3175"` | Código da cooperativa (4 dígitos) |
| `conta_cedente` | String | `"1063679"` | Conta corrente (6 dígitos) |
| `codigo_beneficiario` | String | `"559610"` | Código beneficiário (7 dígitos) |
| `carteira` | String | `"1"` | Tipo carteira (1 = Simples) |
| `sacado` | String/Array | `"Cliente"` ou `["Cliente", "Endereço"]` | Pagador |
| `numero_documento` | String | `"123"` | Número identificador único |
| `nosso_numero` | String | `"140"` | Número sequencial (7 dígitos) |
| `valor_documento` | Float | `100.00` | Valor em reais |
| `data_vencimento` | String | `"2025-12-31"` | Formato: YYYY-MM-DD ou DD/MM/YYYY |

### ⚙️ Campos OPCIONAIS

| Campo | Tipo | Padrão | Descrição |
|-------|------|--------|-----------|
| `formato` | String | `"json"` | `"json"`, `"pdf"`, `"html"`, `"ambos"` |
| `cedente_endereco` | String | - | Endereço completo do cedente |
| `sacado_documento` | String | - | CPF/CNPJ do pagador |
| `sacado_endereco` | String/Array | - | Endereço do pagador |
| `sacado_cidade` | String | - | Cidade do pagador |
| `sacado_uf` | String | - | Estado (2 letras) |
| `sacado_cep` | String | - | CEP formatado |
| `data_documento` | String | Hoje | Data de emissão |
| `data_processamento` | String | Hoje | Data de processamento |
| `instrucoes` | Array | `[]` | Instruções (até 5 linhas) |
| `demonstrativo` | Array | `[]` | Demonstrativo (múltiplas linhas) |
| `especie` | String | `"R$"` | Espécie da moeda |
| `especie_documento` | String | `"DM"` | Tipo documento (DM, DS, etc.) |
| `aceite` | String | `"N"` | Aceite (S/N) |
| `local_pagamento` | String | Padrão Sicoob | Local de pagamento |

---

## 🔓 Decodificando PDF Base64

### Opção 1: Online (rápido)

1. Copie o conteúdo do campo `pdf_base64`
2. Acesse: https://base64.guru/converter/decode/pdf
3. Cole o texto Base64
4. Clique em **"Decode Base64 to PDF"**
5. Baixe o arquivo PDF

### Opção 2: Python

```python
import base64

# Cole o valor do campo pdf_base64
pdf_base64 = "JVBERi0xLjQKJeLjz9MKMSAwIG9iago..."

# Decodifica e salva
with open('boleto.pdf', 'wb') as f:
    f.write(base64.b64decode(pdf_base64))

print("PDF salvo como boleto.pdf")
```

### Opção 3: Bash/Linux

```bash
echo "JVBERi0xLjQKJeLjz9MK..." | base64 -d > boleto.pdf
```

### Opção 4: JavaScript (Node.js)

```javascript
const fs = require('fs');

const pdfBase64 = "JVBERi0xLjQKJeLjz9MK...";
const buffer = Buffer.from(pdfBase64, 'base64');

fs.writeFileSync('boleto.pdf', buffer);
console.log('PDF salvo como boleto.pdf');
```

---

## 🔍 Troubleshooting

### ❌ Erro: "Connection refused"

**Causa:** API não está rodando

**Solução:**
```bash
cd /home/user/python-boleto
python api/app.py
```

---

### ❌ Erro: `{"erro": "Campo obrigatório faltando: codigo_beneficiario"}`

**Causa:** Campo obrigatório não foi enviado

**Solução:** Verifique se todos os campos da seção [Campos Obrigatórios](#-campos-obrigatórios-para-sicoob-756) estão presentes

---

### ❌ Erro: `{"erro": "Banco não suportado: XXX"}`

**Causa:** Código do banco está incorreto

**Solução:** Para Sicoob, use `"codigo_banco": "756"`

---

### ❌ Nosso Número Duplicado

**Problema:** Tentar usar o mesmo `nosso_numero` para múltiplos boletos

**Solução:** Cada boleto deve ter um `nosso_numero` ÚNICO. Exemplo:
```json
{"nosso_numero": "140"}  // Boleto 1
{"nosso_numero": "141"}  // Boleto 2
{"nosso_numero": "142"}  // Boleto 3
```

---

### ❌ Data de Vencimento Inválida

**Problema:** Formato de data incorreto

**Soluções aceitas:**
```json
"data_vencimento": "2025-12-31"    // ✅ YYYY-MM-DD
"data_vencimento": "31/12/2025"    // ✅ DD/MM/YYYY
"data_vencimento": "2025/12/31"    // ❌ Não suportado
"data_vencimento": "31-12-2025"    // ❌ Não suportado
```

---

### ❌ PDF Base64 Muito Grande

**Problema:** Resposta JSON muito grande ao usar `formato: "pdf"`

**Solução:** Use o endpoint `/api/boleto/pdf` para download direto:
```
POST http://localhost:5000/api/boleto/pdf
```

---

## 📝 Dicas Importantes

### 1️⃣ Múltiplos Boletos
Para gerar múltiplos boletos, altere apenas:
- `nosso_numero` (incremente: 140, 141, 142...)
- `numero_documento` (identificador único)

### 2️⃣ Testes Rápidos
Use `formato: "json"` para testes rápidos sem gerar PDF/HTML

### 3️⃣ Validação da Linha Digitável
Após gerar o boleto, valide a linha digitável em:
- App do banco
- https://www.linhadigitavel.com.br/

### 4️⃣ Instrucões e Demonstrativo
Podem ter múltiplas linhas. Exemplo:
```json
"instrucoes": [
  "Linha 1",
  "Linha 2",
  "Linha 3"
]
```

### 5️⃣ Ambiente de Testes
⚠️ **IMPORTANTE:** Este é um ambiente de TESTES. Os boletos gerados são apenas exemplos visuais e **NÃO devem ser usados para pagamentos reais**.

---

## 📊 Exemplo de Resposta Completa

```json
{
  "sucesso": true,
  "dados": {
    "codigo_banco": "756",
    "nome_banco": "Sicoob",
    "linha_digitavel": "75691.31753 01055.961005 00014.080015 2 13180000010000",
    "codigo_barras": "75692131800000100003175310105596100001408001",
    "nosso_numero": "140",
    "nosso_numero_formatado": "140-8",
    "dv_nosso_numero": 8,
    "numero_documento": "123",
    "valor_documento": "100.00",
    "cedente": "Empresa Teste LTDA",
    "cedente_documento": "11.222.333/0001-81",
    "agencia_cedente": "3175",
    "conta_cedente": "1063679",
    "codigo_beneficiario": "559610",
    "carteira": "1",
    "sacado": "Cliente Teste",
    "data_vencimento": "2025-12-31",
    "data_documento": "2025-11-12",
    "data_processamento": "2025-11-12",
    "especie": "R$",
    "especie_documento": "DM",
    "aceite": "N",
    "local_pagamento": "Pagável Preferencialmente nas Cooperativas da Rede Sicoob ou Qualquer Banco até o Vencimento."
  }
}
```

---

## 🎯 Checklist de Testes Recomendados

- [ ] 1. Teste básico (apenas JSON) ✅
- [ ] 2. Gerar PDF (base64) ✅
- [ ] 3. Gerar HTML ✅
- [ ] 4. Download direto PDF ✅
- [ ] 5. Download direto HTML ✅
- [ ] 6. Boleto com desconto/multa ✅
- [ ] 7. Boleto com todos os campos opcionais ✅
- [ ] 8. Múltiplos boletos sequenciais ✅
- [ ] 9. Validar linha digitável ✅
- [ ] 10. Validar código de barras ✅

---

## 📞 Suporte

- **Documentação completa:** `/home/user/python-boleto/README.md`
- **Exemplos de uso:** `/home/user/python-boleto/api/exemplo_uso_sicoob.py`
- **Testes unitários:** `/home/user/python-boleto/tests/test_banco_sicoob.py`
- **Especificações Sicoob:** `/home/user/python-boleto/specs/Sicoob/README.md`

---

**Versão:** 1.0
**Última atualização:** 2025-11-12
**Banco testado:** Sicoob (756)
