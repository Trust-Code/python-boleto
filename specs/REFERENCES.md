# Referências Atualizadas - Documentação CNAB e Boletos (2024-2025)

Este documento contém referências atualizadas sobre geração de boletos, arquivos CNAB de remessa e retorno para todas as instituições bancárias suportadas pelo python-boleto.

**Última atualização**: 11 de Novembro de 2025

---

## 📋 Índice

- [FEBRABAN - Padrão Nacional](#febraban---padrão-nacional)
- [Banco do Brasil (001)](#banco-do-brasil-001)
- [Bradesco (237)](#bradesco-237)
- [Caixa Econômica Federal (104)](#caixa-econômica-federal-104)
- [Itaú (341)](#itaú-341)
- [Santander (033)](#santander-033)
- [Sicoob (756)](#sicoob-756)
- [Sicredi (748)](#sicredi-748)
- [Banrisul (041)](#banrisul-041)
- [HSBC (399)](#hsbc-399)
- [Cecred (085)](#cecred-085)
- [Recursos Adicionais](#recursos-adicionais)

---

## FEBRABAN - Padrão Nacional

A FEBRABAN (Federação Brasileira de Bancos) define os padrões nacionais para troca de arquivos bancários.

### CNAB 240 - Padrão Moderno

**Portal Oficial:**
- 🌐 https://portal.febraban.org.br/pagina/3053/33/pt-br/layout-240

**Versão Atual:**
- **Layout FEBRABAN CNAB 240** - Versão 10.3 e superiores
- Última atualização significativa: **Abril/2025**

**Características:**
- 4 segmentos de 240 posições
- Suporta mais informações por título
- Permite serviços de banco correspondente
- Agendamento de pagamentos
- Pagamento de contas

**Documentação de Referência:**
- 📄 [Layout Padrão FEBRABAN 240](https://www.banese.com.br/conteudo/uploads/2024/01/Layout-do-Servico-de-Cobranca-CNAB240.pdf) - Versão 6.0

### CNAB 400 - Padrão Legado

**Características:**
- 400 posições por registro
- Menos informações que CNAB 240
- Ainda utilizado por muitos bancos
- Mais simples e direto

**Observação:** Alguns bancos estão descontinuando o suporte a CNAB 400.

---

## Banco do Brasil (001)

### Documentação Oficial

**Portal de Layouts:**
- 🌐 https://www.bb.com.br/site/pro-seu-negocio/aplicativos-leiautes-de-arquivos/

**CNAB 240:**
- 📄 Layout CNAB240 - Cobrança Cedente (remessa e retorno)
- **Versão 10.11** - Vigência: 01/07/2024
- Novidade: Segmento J-53 obrigatório para certas condições

**CNAB 400:**
- 📄 CBR641 - Arquivo de Remessa (400 caracteres/linha)
- 📄 [CBR643 - Arquivo de Retorno](https://www.bb.com.br/docs/pub/emp/empl/dwn/Doc2628CBR643Pos7.pdf) (400 caracteres/linha)

### Particularidades BB

- Requer download do layout FEBRABAN + documento de particularidades do BB
- Convênios: 4, 6, 7 ou 8 dígitos
- Carteira mais usada: 18 (Cobrança Rápida com Registro)

### Links Úteis

- 📚 [Confluence - BB CNAB 240 e 400 via API](https://qualityautomacao.atlassian.net/wiki/spaces/webPosto/pages/5603360/Banco+do+Brasil+Arquivo+CNAB+240+e+400+e+via+API)

---

## Bradesco (237)

### Documentação Oficial

**CNAB 240:**
- 📄 [Padrão FEBRABAN 240 Posições V6.0](https://banco.bradesco/assets/pessoajuridica/pdf/MPO-Troca-Arquivos-Layout-240P.pdf)

**CNAB 400:**
- 📄 [Cobrança Bradesco - Layout CNAB 400](https://suporte.quarta.com.br/LayOuts/4008-524-0121-08_Layout_Cobrança-Versão_Português.PDF)

### Atualizações Recentes

- **Novembro 2024**: Ajustes em CNAB 400 e integração via API
- **2024**: Validação de instruções e códigos de movimento

### Particularidades Bradesco

- Formato agência: 0000-0 (4 dígitos + DV)
- Formato conta: 0000000-0 (7 dígitos + DV)
- Nosso número: 11 dígitos
- Carteiras principais: 06 (com registro), 09 (sem registro)

### Recursos

- 🔧 [Instruções e Códigos - Bradesco](https://atendimento.tecnospeed.com.br/hc/pt-br/articles/360047976053-Instruções-e-códigos-aceitos-para-o-Bradesco)
- 📚 [Manual Técnico de Integração](https://site.crosp.org.br/uploads/editais_alterados/8a0a9a2f92b3ed4e971e0b57d744b4b9.pdf) - Versão 2.0 (2018)

---

## Caixa Econômica Federal (104)

### Documentação Oficial - SIGCB

**CNAB 240:**
- 📄 [Manual de Leiaute CNAB 240 - SIGCB](https://www.caixa.gov.br/Downloads/cobranca-caixa/Manual_de_Leiaute_de_Arquivo_Eletronico_CNAB_240.pdf)
- 📄 [Layout CNAB 240 - SIGCB Cobrança](https://afsys.com.br/download/sigcb_layout_240.pdf)
- **Versão**: 67.119 v014 micro 30

**CNAB 400:**
- 📄 [Layout CNAB 400 - SIGCB](https://afsys.com.br/download/sigcb_layout_400.pdf)

### Código de Barras e QR Code

- 📄 [Especificação Código de Barras SIGCB](https://www.caixa.gov.br/Downloads/cobranca-caixa/ESP_COD_BARRAS_SIGCB_COBRANCA_CAIXA.pdf) - OUT/2022
- Suporte a boletos híbridos com QR Code PIX

### ⚠️ Atualização Importante 2025

**Fator de Vencimento:**
- A partir de **22/02/2025**, o fator de vencimento retornou ao contador inicial
- **Novo início: FATOR 1000**
- Crítico para geração de boletos em 2025!

### Sistemas Caixa

1. **SINCO** (Sistema de Cobrança):
   - Cobrança Sem Registro (SR)
   - Nosso número: 10 dígitos

2. **SIGCB** (Sistema de Gestão de Cobrança Bancária):
   - Cobrança Com Registro (CR)
   - Nosso número: 17 dígitos
   - Requer código do beneficiário

### Recursos

- 📚 [Configurar Carteira Caixa 240p](https://documentacao.citelsoftware.com.br/configurar-carteira-caixa-economica-federal-240p-erp-autcom-doc-9/)

---

## Itaú (341)

### Documentação Oficial

**CNAB 240:**
- 📄 [Layout FEBRABAN 240 - Cobrança Bancária](https://download.itau.com.br/bankline/cobranca_cnab240.pdf)

**CNAB 400:**
- 📄 [Layout CNAB 400 - Cobrança Bancária](https://download.itau.com.br/bankline/layout_cobranca_400bytes_cnab_itau.pdf)
- 📄 [CNAB 400 com Mensagem](https://download.itau.com.br/bankline/cobranca_cnab400_mensagem.pdf)
- 📄 [CNAB 400 Itaubba](https://download.itau.com.br/bankline/itaubba/cobranca_400_itaubba.pdf) - Versão 7.0

### Particularidades Itaú

- Carteiras principais: 109, 175, 174, 178, 104, 112, 115, 188, 147
- Nosso número: até 8 dígitos + DV (Módulo 10)
- DV agência/conta: Módulo 10
- Layouts remessa e retorno devem usar o mesmo CNAB (240 ou 400)

### Recursos

- 🔧 [Instruções e Códigos - Itaú](https://atendimento.tecnospeed.com.br/hc/pt-br/articles/360047971973-Instruções-e-códigos-aceitos-para-o-Itaú)
- 📚 [Wiki - Banco Itaú CNAB](https://wiki-erp.ixcsoft.com.br/documentacao/guias-tutoriais/carteira-de-cobranca/integracoes-carteira-de-cobranca/integracoes-bancarias---remessa-e-retorno-manual/integracoes/banco-itau---cnab.html)

---

## Santander (033)

### Documentação Oficial

**CNAB 240 - Versão Mais Recente:**
- 📄 [Layout Cobrança H7815 - CNAB 240 Versão 8.3](https://cms.santander.com.br/sites/WPS/documentos/arq-layout-de-arquivos-download-cob240ptbr/25-06-13_130421_cnab-240-abril-2025-ptbr.pdf)
- **Versão 8.3 - Abril/2025** ✨ MAIS RECENTE

**Versões Anteriores:**
- 📄 [Versão 6 - Fevereiro/2023](https://cms.santander.com.br/sites/WPS/documentos/arq-cobranca-portugues-out23/23-10-24_142404_h7815layoutcobrancacnab240.pdf)
- 📄 [Versão Janeiro/2022](https://cms.santander.com.br/sites/WPS/documentos/arq-cobranca-portugues-jan22/22-01-13_181210_cobran%C3%A7a+portugu%C3%AAs.pdf)

### Novidades Versão 8.3 (Abril 2025)

- Atualizações em códigos de movimento
- Ajustes em segmentos P, Q e Y03
- Suporte aprimorado para QR Code/PIX
- TXID mínimo de 26 caracteres (único por boleto)

### Particularidades Santander

- **IOS** (Identificador de Operação Santander): 1 dígito
  - 0: Sem Registro
  - 2: Com Registro
- Carteiras: 101 (com registro), 102 (sem registro), 201 (penhor)
- Nosso número: até 13 dígitos

### Recursos

- 🔧 [Instruções e Códigos - Santander](https://atendimento.tecnospeed.com.br/hc/pt-br/articles/360047341994-Instruções-e-códigos-aceitos-para-o-Santander)
- 📚 [Pagamento a Fornecedores CNAB 240](https://cms.santander.com.br/sites/WPS/documentos/arq-layout-pagamento-fornecedores-set24/24-09-23_125839_pagamento-a-fornecedores-layout-cnab-240-v.11.6.pdf) - Set/2024

---

## Sicoob (756)

### ⚠️ Atualização Importante

**O Sicoob descontinuou o suporte a CNAB 400!**
- ✅ Apenas CNAB 240 FEBRABAN é suportado
- ❌ CNAB 400 não está mais disponível

### Documentação Oficial

**CNAB 240:**
- 📄 [Layout CNAB 240 - Sicoob](https://www.sicoob.com.br/documents/3068856/0/layout-cnab-240.xls/5bfadf52-4278-3d28-0b69-b09b467aad45?t=1614120550911)
- 📄 Layout FEBRABAN - CNAB240 v10.3

**Validador:**
- 🔧 [Validador CNAB Sicoob](https://www.sicoob.com.br/web/sicoob/validador-cnab)

**Manual de Cobrança:**
- 📄 [Manual Cobrança Bancária - Sicoob Coopcred](https://www.coopcred.com.br/arquivos/manual-cobranca-bancaria.pdf)

### Particularidades Sicoob

- Sistema cooperativista
- Modalidade principal: 01 (Simples com Registro)
- Nosso número: 7 dígitos + DV (Módulo 11)
- Suporta parcelamento (campo parcela)
- Requer homologação para uso de sistema próprio

### Recursos

- 🔧 [Instruções e Códigos - Sicoob](https://atendimento.tecnospeed.com.br/hc/pt-br/articles/360048033913-Instruções-e-códigos-aceitos-para-o-Sicoob)
- 📚 [Confluence - Sicoob CNAB 240](https://qualityautomacao.atlassian.net/wiki/spaces/webPosto/pages/5407684/Sicoob+CNAB+240+e+400)
- 📚 [Configurar Carteira Sicoob 240p](https://documentacao.citelsoftware.com.br/configurar-carteira-sicoob-240p-erp-autcom-doc-9/)

---

## Sicredi (748)

### Documentação Oficial

**CNAB 240:**
- 📄 [Manual CNAB 240 - Sicredi](https://www.sicredi.com.br/media/produtos/filer_public/2024/02/15/pagamento-a-fornecedores-layout-cnab-240.pdf)
- 📄 [Manual Pagamentos CNAB 240 FEBRABAN](https://marca.sicredi.com.br/media/brandplace/filer_public/2024/07/22/media_produtos_manual_pagamentos_cnab-240-v2-3.pdf) - Versão 2.3 (Jul/2024)

**CNAB 400:**
- 📄 Manual CNAB 400 disponível no portal Sicredi

### Particularidades Sicredi

- Sistema cooperativista
- **Nosso número composto**: AABYYBNNNNN-D
  - AA: Código cooperativa (2 dígitos)
  - B: Posto (1 dígito)
  - YY: Ano atual (2 dígitos)
  - B: Byte de geração (1 dígito)
  - NNNNN: Sequencial (5 dígitos)
  - D: DV
- Carteira principal: A (Simples)
- Limite: 99.999 títulos por ano/posto/byte

### Diferenças CNAB 240 vs 400

**CNAB 400:**
- Menos informações (400 posições)
- Mais rápido e simples
- Carteiras simples e garantidas
- Serviços de correio e protesto

**CNAB 240:**
- 4 segmentos de 240 posições
- Mais títulos por arquivo
- Serviços adicionais (correspondente bancário, agendamento)

### Recursos

- 🔧 [Instruções e Códigos - Sicredi](https://atendimento.tecnospeed.com.br/hc/pt-br/articles/16914802172311-Instruções-e-códigos-aceitos-para-o-Sicredi)
- 📚 [Configurar Carteira Sicredi 400p](https://documentacao.citelsoftware.com.br/configurar-carteira-sicredi-400p-erp-autcom-doc-9/)

---

## Banrisul (041)

### Documentação Oficial

**CNAB 240:**
- 📄 [Cobrança Banrisul - Layout FEBRABAN CNAB 240 v10.3](https://www.banrisul.com.br/bob/data/LeiauteBanrisulFebraban_pdr240_v103_10032021.pdf)
- Atualizado: 10/03/2021
- Extensão de arquivo: `.240`

**CNAB 400:**
- 📄 [Cobrança Eletrônica Banrisul - CNAB 400](http://www.cybersulinformatica.com.br/download/Bancos/Banrisul/CobrancaEletronicaBanrisul_pdr400_vrs27042018_ed07.pdf)
- Versão: 27/04/2018 - Edição 07

**Contas a Pagar:**
- 📄 [Layout Banrisul CNAB 240](https://www.banrisul.com.br/bob/data/Contas_a_Pagar_BRR_Layout_Banrisul_CNAB_240_27062018.pdf)
- 📄 [Layout FEBRABAN CNAB 240](https://www.banrisul.com.br/bob/data/Contas-Pagar-BRR-Layout-FEBRABAN-CNAB240-14022023.pdf) - 14/02/2023

### Homologação

**Importante:** Arquivos e boletos devem ser homologados em fase de testes antes da produção.

**Contato para Testes:**
- 📧 atendimento_teste_cobranca@banrisul.com.br

### Recursos

- 🔧 [Instruções e Códigos - Banrisul](https://atendimento.tecnospeed.com.br/hc/pt-br/articles/4942478796311-Instruções-e-códigos-aceitos-para-o-Banrisul)
- 🌐 [Portal Banrisul - Serviços](https://www.banrisul.com.br/bob/link/bobw00hn_servico_detalhe.aspx?secao_id=998&campo=281)

---

## HSBC (399)

### ⚠️ Status do HSBC no Brasil

**IMPORTANTE:** O HSBC Brasil foi adquirido pelo Bradesco em 2016.
- Títulos antigos ainda podem ser válidos
- Novas emissões podem não ser aceitas
- Verifique com o banco antes de usar
- Considere migração para outro banco

### Documentação Disponível

**CNAB 400:**
- 📄 [Layout HSBC CNAB 400 - Cobrança](https://help.foccoerp.com.br/assets/Programas/FoccoERP/Cadastros%20Auxiliares/Financeiro/Layout_HSBC-269_CNAB400-Cobran%C3%A7a.pdf) - Janeiro 2021

**CNAB 240:**
- 📄 [HSBC FEBRABAN CNAB 240](https://suporte.quarta.com.br/LayOuts/Bancos/19-HSBC(febraban).pdf)

### Carteiras HSBC

- **CNR** - Cobrança Não Registrada (sem registro)
- **CSB** - Cobrança Sem Papel (com registro)

### Particularidades HSBC

- Código do cedente: 7 dígitos
- Nosso número sequencial: 5 dígitos
- Nosso número completo: 13 dígitos + DV
- Agência pode ser '0000'

### Recursos

- 📚 [HSBC - Configuração de Boleto](https://ajuda.gestaoclick.com.br/hc/pt-br/articles/360047328254-HSBC-dados-para-configuração-de-boleto)

---

## Cecred (085)

### Documentação Oficial

**CNAB 240:**
- 📄 [Manual Técnico de Cobrança Bancária - CNAB 240](https://www.yumpu.com/pt/document/view/58013359/manual-tecnico-de-cobranca-bancaria-cnab-240-posicoes-cecred)
- 📄 [Manual Cecred Completo](https://usermanual.wiki/Document/ManualCecred.646638359/help)
- **Versão 01** - Novembro 2013

### Integração Ailos

**Nota:** Cecred faz parte do sistema Ailos (cooperativas de crédito).

**Código do Banco:** 085

### Recursos

- 📚 [Configurar Carteira Cecred 240p](https://documentacao.citelsoftware.com.br/configurar-carteira-cecred-240p-erp-autcom-doc-9/)
- 📚 [Configurando Cobrança Ailos (Cecred)](https://ajuda.omie.com.br/pt-BR/articles/499081-configurando-a-cobranca-bancaria-do-ailos-cecred-085)
- 📚 [Wiki - Ailos (Cecred)](https://wiki.ixcsoft.com.br/pt-br/Cadastros/Financeiro/Carteira_de_cobran%C3%A7a/Carteira_de_cobran%C3%A7a_bancos/banco_ailos)

### Estrutura CNAB 240

- Header de arquivo
- Lotes de serviço/produto
- Trailer de arquivo
- Cada registro com formas específicas de utilização

---

## Recursos Adicionais

### Blogs e Artigos Técnicos

**TecnoSpeed:**
- 📚 [CNAB 240 e 400: Padrões de Remessa e Retorno](https://blog.tecnospeed.com.br/padroes-de-remessa-e-de-retorno/)
- 📚 [CNAB 240: Guia Completo](https://blog.tecnospeed.com.br/cnab-240/)

**Vindi:**
- 📚 [CNAB 240 e 400: Diferenças](https://blog.vindi.com.br/cnab-240-e-cnab-400/)

**Qive:**
- 📚 [Arquivo CNAB: O que é e como funciona](https://qive.com.br/blog/cnab/)

### Repositórios GitHub

**CNAB Layouts:**
- 🔧 [glauberportella/cnab-layouts](https://github.com/glauberportella/cnab-layouts)
- 🔧 [eduardordm/cnab240](https://github.com/eduardordm/cnab240)
- 📚 [CNAB Layouts Online](https://glauberportella.github.io/cnab-layouts/)

### Ferramentas de Validação

- 🔧 [Validador CNAB Sicoob](https://www.sicoob.com.br/web/sicoob/validador-cnab)
- 🔧 BTG Pactual: [CNAB FEBRABAN 240 Docs](https://developers.empresas.btgpactual.com/docs/cnab-febraban-240-posi%C3%A7%C3%B5es)

---

## 📝 Notas Importantes

### Homologação

**Sempre homologue antes de produção:**
1. Solicite ambiente de testes ao banco
2. Valide código de barras e linha digitável
3. Teste envio de remessa e recebimento de retorno
4. Confirme liquidação de títulos de teste
5. Documente todos os testes realizados

### Diferenças CNAB 240 vs 400

| Característica | CNAB 400 | CNAB 240 |
|----------------|----------|----------|
| Posições por linha | 400 | 240 |
| Informações | Menos | Mais |
| Segmentos | Não | Sim (4 segmentos) |
| Serviços extras | Limitado | Amplo |
| Títulos por arquivo | Menos | Mais |
| Complexidade | Simples | Maior |
| Futuro | Legado | Padrão atual |

### Recomendações

1. **Use CNAB 240 para novos projetos**
   - Mais moderno e completo
   - Suporte a mais funcionalidades
   - Melhor para integração com APIs

2. **Mantenha CNAB 400 apenas se necessário**
   - Alguns bancos estão descontinuando
   - Considere migração para CNAB 240

3. **Consulte sempre a documentação mais recente**
   - Bancos atualizam layouts regularmente
   - Mudanças podem afetar integração
   - Inscreva-se em newsletters dos bancos

4. **Mantenha versionamento**
   - Documente versão do layout usada
   - Guarde histórico de mudanças
   - Facilita troubleshooting

### Mudanças Críticas para 2025

1. **Caixa Econômica Federal:**
   - Novo fator de vencimento a partir de 22/02/2025
   - Início: FATOR 1000

2. **Santander:**
   - Versão 8.3 de Abril/2025 com novos segmentos

3. **Sicoob:**
   - CNAB 400 descontinuado
   - Use apenas CNAB 240

---

## 🔄 Histórico de Atualizações

| Data | Mudança |
|------|---------|
| 11/11/2025 | Criação do documento com referências atualizadas |
| 11/11/2025 | Inclusão de informações sobre fator vencimento Caixa 2025 |
| 11/11/2025 | Adição do layout Santander v8.3 Abril/2025 |
| 11/11/2025 | Nota sobre descontinuação CNAB 400 no Sicoob |

---

## 📞 Contatos Úteis

### Suporte dos Bancos

Sempre consulte o gerente de relacionamento ou suporte técnico do seu banco para:
- Obter layouts atualizados
- Esclarecer dúvidas específicas
- Solicitar homologação
- Reportar problemas

### Comunidade

- 💬 Issues no GitHub do python-boleto
- 💬 Fóruns de desenvolvedores
- 💬 Grupos de discussão sobre integração bancária

---

**Disclaimer:** Este documento contém referências coletadas de fontes públicas e deve ser usado como guia inicial. Sempre consulte a documentação oficial do banco para informações definitivas e atualizadas.
