# 📚 Índice Completo - Testes Postman e API Sicoob

## 🎯 Visão Geral

Este guia contém todos os recursos necessários para testar a API de boletos do Sicoob usando Postman, cURL ou scripts automatizados.

---

## 📁 Arquivos Criados

### 1. 📖 Documentação

| Arquivo | Descrição |
|---------|-----------|
| `GUIA_TESTES_POSTMAN_SICOOB.md` | **Guia completo** com instruções detalhadas, exemplos, troubleshooting |
| `TESTES_POSTMAN_INDICE.md` | Este arquivo - índice de todos os recursos |
| `exemplos_json/README.md` | Documentação específica dos exemplos JSON |

### 2. 🔧 Collection Postman

| Arquivo | Descrição |
|---------|-----------|
| `postman_sicoob_examples.json` | **Collection completa** com 12 exemplos prontos para importar no Postman |

**Como usar:**
1. Abra o Postman
2. Clique em **Import**
3. Selecione o arquivo `postman_sicoob_examples.json`
4. Todos os 12 exemplos aparecerão na sidebar

### 3. 📄 Exemplos JSON Individuais

Todos os arquivos estão em: **`exemplos_json/`**

| Arquivo | Tipo | Descrição |
|---------|------|-----------|
| `01_basico_json.json` | Básico | Boleto simples com campos mínimos |
| `02_com_pdf.json` | PDF | Escola Skippers - retorna PDF em Base64 |
| `03_com_html.json` | HTML | Boleto retorna HTML renderizável |
| `04_ambos_pdf_html.json` | Ambos | Retorna JSON + PDF + HTML |
| `05_empresa_telecom_vox.json` | PDF | Empresa telecom (caso real) |
| `06_academia_desconto_multa.json` | PDF | Academia com desconto e multa |
| `07_condominio.json` | PDF | Taxa de condomínio |
| `08_completo_todos_campos.json` | PDF | Todos os campos opcionais preenchidos |

**Como usar:**
```bash
# Copiar conteúdo
cat exemplos_json/01_basico_json.json

# Testar com cURL
curl -X POST http://localhost:5000/api/boleto/gerar \
  -H "Content-Type: application/json" \
  -d @exemplos_json/01_basico_json.json
```

### 4. 🤖 Scripts Automatizados

| Script | Linguagem | Descrição |
|--------|-----------|-----------|
| `test_all_examples.py` | Python | Testa TODOS os exemplos automaticamente |
| `decode_pdf_base64.py` | Python | Decodifica PDF Base64 para arquivo .pdf |
| `quick_test.sh` | Bash | Teste rápido da API (health, bancos, boleto) |

---

## 🚀 Quick Start

### 1️⃣ Iniciar a API

```bash
cd /home/user/python-boleto
python api/app.py
```

A API ficará disponível em: **http://localhost:5000**

### 2️⃣ Verificar se está funcionando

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

### 3️⃣ Escolha seu método de teste

#### 🔷 Opção A: Postman (Recomendado)

1. Importe: `postman_sicoob_examples.json`
2. Execute qualquer dos 12 exemplos
3. Veja os resultados na interface gráfica

#### 🔷 Opção B: Script Automatizado

```bash
python test_all_examples.py
```

Testa todos os 8 exemplos JSON automaticamente e mostra relatório.

#### 🔷 Opção C: Teste Rápido (Bash)

```bash
./quick_test.sh
```

Executa 3 testes básicos rapidamente.

#### 🔷 Opção D: cURL Manual

```bash
curl -X POST http://localhost:5000/api/boleto/gerar \
  -H "Content-Type: application/json" \
  -d @exemplos_json/01_basico_json.json
```

---

## 📊 Endpoints da API

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/health` | Verifica status da API |
| GET | `/api/bancos` | Lista bancos disponíveis |
| POST | `/api/boleto/gerar` | Gera boleto (JSON/PDF/HTML) |
| POST | `/api/boleto/pdf` | Download direto do PDF |
| POST | `/api/boleto/html` | Retorna HTML direto |

---

## 🎓 Exemplos de Uso

### Exemplo 1: Boleto Básico (Postman)

**Endpoint:** `POST http://localhost:5000/api/boleto/gerar`

**Headers:**
```
Content-Type: application/json
```

**Body (JSON):**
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

**Resposta:**
```json
{
  "sucesso": true,
  "dados": {
    "linha_digitavel": "75691.31753 01055.961005 00014.080015 2 13180000010000",
    "codigo_barras": "75692131800000100003175310105596100001408001",
    "nosso_numero_formatado": "140-8",
    ...
  }
}
```

### Exemplo 2: Download Direto de PDF (cURL)

```bash
curl -X POST http://localhost:5000/api/boleto/pdf \
  -H "Content-Type: application/json" \
  -d @exemplos_json/02_com_pdf.json \
  --output boleto_sicoob.pdf
```

### Exemplo 3: Decodificar PDF Base64

**Opção 1: Script Python**
```bash
# Cole o Base64 diretamente
python decode_pdf_base64.py "JVBERi0xLjQK..." boleto.pdf

# Ou extraia de arquivo JSON
python decode_pdf_base64.py --json response.json boleto.pdf
```

**Opção 2: Online**
1. Copie o conteúdo do campo `pdf_base64`
2. Acesse: https://base64.guru/converter/decode/pdf
3. Cole e baixe o PDF

---

## 📋 Campos do Sicoob

### ✅ Obrigatórios

```json
{
  "codigo_banco": "756",
  "cedente": "Nome do Beneficiário",
  "cedente_documento": "11.222.333/0001-81",
  "agencia_cedente": "3175",
  "conta_cedente": "1063679",
  "codigo_beneficiario": "559610",
  "carteira": "1",
  "sacado": "Nome do Pagador",
  "numero_documento": "123",
  "nosso_numero": "140",
  "valor_documento": 100.00,
  "data_vencimento": "2025-12-31"
}
```

### ⚙️ Opcionais Importantes

```json
{
  "formato": "json|pdf|html|ambos",
  "cedente_endereco": "Rua Exemplo, 123",
  "sacado_documento": "111.222.333-44",
  "sacado_endereco": ["Rua", "Cidade"],
  "instrucoes": ["Linha 1", "Linha 2"],
  "demonstrativo": ["Detalhes", "do boleto"]
}
```

---

## 🧪 Testes Automatizados

### Testar Todos os Exemplos

```bash
python test_all_examples.py
```

**Saída:**
```
🧪 TESTE AUTOMATIZADO - API BOLETOS SICOOB
✅ API está rodando!
📁 Encontrados 8 arquivos para testar

============================================================
📄 Testando: 01_basico_json.json
============================================================
✅ Boleto gerado com sucesso!
   - Linha Digitável: 75691.31753 01055.961005 00014.080015...
   - Código de Barras: 75692131800000100003175310105596100001408001
   ...

📊 RESUMO DOS TESTES
============================================================
✅ PASSOU - 01_basico_json.json
✅ PASSOU - 02_com_pdf.json
...
Total: 8/8 testes passaram
🎉 Todos os testes passaram!
```

---

## 🔍 Troubleshooting

### Problema: API não responde

**Solução:**
```bash
cd /home/user/python-boleto
python api/app.py
```

### Problema: Erro "Campo obrigatório faltando"

**Solução:** Verifique se todos os campos obrigatórios estão presentes (veja lista acima)

### Problema: Nosso Número duplicado

**Solução:** Cada boleto deve ter `nosso_numero` único. Incremente: 140, 141, 142...

### Problema: PDF Base64 muito grande

**Solução:** Use endpoint `/api/boleto/pdf` para download direto:
```bash
curl -X POST http://localhost:5000/api/boleto/pdf \
  -d @exemplos_json/02_com_pdf.json \
  --output boleto.pdf
```

---

## 📖 Documentação Adicional

| Documento | Localização |
|-----------|-------------|
| Guia Completo Postman | `GUIA_TESTES_POSTMAN_SICOOB.md` |
| Exemplos JSON | `exemplos_json/README.md` |
| API Flask | `api/app.py` |
| Exemplos Python | `api/exemplo_uso_sicoob.py` |
| Testes Unitários | `tests/test_banco_sicoob.py` |
| Specs Sicoob | `specs/Sicoob/README.md` |

---

## 🎯 Checklist de Testes

- [ ] Health check da API
- [ ] Listar bancos disponíveis
- [ ] Gerar boleto básico (JSON)
- [ ] Gerar boleto com PDF
- [ ] Gerar boleto com HTML
- [ ] Download direto de PDF
- [ ] Download direto de HTML
- [ ] Testar desconto e multa
- [ ] Testar todos os campos opcionais
- [ ] Validar linha digitável
- [ ] Decodificar PDF Base64

---

## 💡 Dicas Pro

1. **Testes Rápidos:** Use `formato: "json"` para não gerar PDF/HTML
2. **Múltiplos Boletos:** Incremente apenas `nosso_numero` e `numero_documento`
3. **Validação:** Valide a linha digitável em https://www.linhadigitavel.com.br/
4. **Performance:** Use scripts automatizados para testar múltiplos cenários
5. **Debug:** Leia os logs da API quando algo falhar

---

## 📞 Recursos

- **Postman Collection:** `postman_sicoob_examples.json`
- **Exemplos JSON:** Pasta `exemplos_json/`
- **Scripts:** `test_all_examples.py`, `decode_pdf_base64.py`, `quick_test.sh`
- **Documentação:** `GUIA_TESTES_POSTMAN_SICOOB.md`

---

**Versão:** 1.0
**Data:** 2025-11-12
**Banco:** Sicoob (756)
**Status:** ✅ Pronto para uso
