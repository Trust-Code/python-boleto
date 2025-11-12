# 📁 Exemplos JSON para Testes Postman

Esta pasta contém exemplos prontos de payloads JSON para testar a API de boletos Sicoob.

## 📋 Arquivos Disponíveis

| Arquivo | Descrição | Endpoint | Formato |
|---------|-----------|----------|---------|
| `01_basico_json.json` | Exemplo básico com campos mínimos | `/api/boleto/gerar` | JSON |
| `02_com_pdf.json` | Boleto Escola Skippers com PDF | `/api/boleto/gerar` | PDF (base64) |
| `03_com_html.json` | Boleto com HTML | `/api/boleto/gerar` | HTML |
| `04_ambos_pdf_html.json` | Retorna PDF + HTML | `/api/boleto/gerar` | Ambos |
| `05_empresa_telecom_vox.json` | Exemplo empresa telecom | `/api/boleto/gerar` ou `/api/boleto/pdf` | PDF |
| `06_academia_desconto_multa.json` | Academia com desconto/multa | `/api/boleto/gerar` | PDF |
| `07_condominio.json` | Taxa de condomínio | `/api/boleto/gerar` | PDF |
| `08_completo_todos_campos.json` | Exemplo completo com todos os campos | `/api/boleto/gerar` | PDF |

## 🚀 Como Usar

### No Postman:

1. **Criar nova requisição:**
   - Método: `POST`
   - URL: `http://localhost:5000/api/boleto/gerar`
   - Headers: `Content-Type: application/json`

2. **Copiar o conteúdo do arquivo JSON:**
   ```bash
   cat 01_basico_json.json
   ```

3. **Colar no Body do Postman:**
   - Selecione `Body` → `raw` → `JSON`
   - Cole o conteúdo copiado

4. **Enviar requisição:**
   - Clique em **Send**

### Via cURL (Linha de comando):

```bash
# Exemplo básico
curl -X POST http://localhost:5000/api/boleto/gerar \
  -H "Content-Type: application/json" \
  -d @01_basico_json.json

# Baixar PDF direto
curl -X POST http://localhost:5000/api/boleto/pdf \
  -H "Content-Type: application/json" \
  -d @02_com_pdf.json \
  --output boleto.pdf
```

## 📝 Customizar Exemplos

Para criar seus próprios boletos, edite os campos:

### Campos que devem ser ÚNICOS:
- `nosso_numero`: Incremente para cada novo boleto (ex: 140, 141, 142...)
- `numero_documento`: Identificador único do documento

### Campos comuns para alterar:
- `valor_documento`: Valor do boleto
- `data_vencimento`: Data de vencimento
- `sacado`: Nome do pagador
- `instrucoes`: Instruções personalizadas
- `demonstrativo`: Detalhamento do boleto

## ⚠️ Importante

- **Sempre inicie a API antes de testar:**
  ```bash
  cd /home/user/python-boleto
  python api/app.py
  ```

- **Verifique se a API está rodando:**
  ```bash
  curl http://localhost:5000/api/health
  ```

- **Cada boleto deve ter `nosso_numero` único**

## 🔗 Links Úteis

- **Guia completo:** `../GUIA_TESTES_POSTMAN_SICOOB.md`
- **Collection Postman:** `../postman_sicoob_examples.json`
- **Documentação da API:** `../api/README.md` (se existir)
- **Exemplos Python:** `../api/exemplo_uso_sicoob.py`

## 📊 Resultados Esperados

### Exemplo 01 (Básico JSON):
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

### Exemplo 02 (Com PDF):
```json
{
  "sucesso": true,
  "dados": { ... },
  "pdf_base64": "JVBERi0xLjQKJeLjz9MKMSAwIG9iago..."
}
```

## 🎯 Testes Recomendados

1. ✅ Teste básico (01)
2. ✅ Gerar PDF (02)
3. ✅ Gerar HTML (03)
4. ✅ Gerar ambos (04)
5. ✅ Cenário real - Telecom (05)
6. ✅ Desconto e multa (06)
7. ✅ Condomínio (07)
8. ✅ Completo com todos campos (08)

---

**Dica:** Use o exemplo `01_basico_json.json` para testes rápidos e `08_completo_todos_campos.json` para validar todos os recursos.
