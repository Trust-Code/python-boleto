### Documentação Atualizada da Caixa Econômica Federal para Geração de Boletos e CNAB (Remessa e Retorno)

Com base em buscas realizadas em fontes oficiais e relacionadas (como o site da CAIXA e da FEBRABAN), compilei as informações mais recentes disponíveis em novembro de 2025. A CAIXA utiliza o padrão CNAB 240 para troca de arquivos de cobrança bancária, abrangendo tanto a modalidade SIGCB (com registro) quanto SINCO (sem registro). Os manuais oficiais estão hospedados no site da CAIXA (www.caixa.gov.br), na seção de Cobrança Bancária para empresas.

#### 1. **Manual de Leiaute de Arquivo Eletrônico CNAB 240**
   - **Link oficial**: [Manual_de_Leiaute_de_Arquivo_Eletronico_CNAB_240.pdf](https://www.caixa.gov.br/Downloads/cobranca-caixa/Manual_de_Leiaute_de_Arquivo_Eletronico_CNAB_240.pdf)
   - **Versão e Data**: Versão atual (baseada em atualizações da FEBRABAN V10.9 de agosto/2023, adaptada pela CAIXA). Não há data específica no snippet, mas é o documento padrão para 2025.
   - **Resumo Principal**:
     - Apresenta o padrão de troca de informações entre a CAIXA e beneficiários para cobrança bancária.
     - **Remessa (Envio de Arquivos)**: Estrutura para inclusão, alteração, baixa e protesto de títulos. Inclui segmentos como Header de Arquivo, Header de Lote, Segmento P (dados do título), Q (sacado/avalista), R (multa/desconto), S (mensagens/impressão) e Y (informações complementares). Para SIGCB (com registro), exige Nosso Número com 17 posições (ex: XYNNNNNNNNNNNNNNN-D, onde X=1 para registrada). Para SINCO (sem registro), similar, mas com X=2.
     - **Retorno (Recebimento de Arquivos)**: Processa confirmações, liquidações e rejeições. Segmentos T (dados do título), U (valores pagos), W (informações fiscais) e Y (complementares). Inclui códigos de ocorrência (ex: 02 - Entrada Confirmada, 06 - Liquidação).
     - **Diferenças SIGCB/SINCO**: O manual cobre ambas as modalidades. SIGCB requer registro prévio e permite protesto automático; SINCO é para emissão sem registro, com foco em boletos simples. Observações exclusivas da CAIXA para status (ex: -PRODUCA para produção).
     - **Estrutura Exemplar (Simplificada)**:
       - **Header de Arquivo**: Posições 1-3: Código Banco (104), 8-8: Tipo Remessa/Retorno (1=Remessa, 2=Retorno).
       - **Segmento P (Remessa)**: Inclui Nosso Número, Data Vencimento, Valor Título.
       - **Segmento T/U (Retorno)**: T para identificação, U para valores (principal, juros, multa).
     - **Recomendações**: Use codificação UTF-8, arquivos com 240 posições por linha. Teste obrigatório antes de produção.

#### 2. **Especificações Técnicas para Emissão de Boletos de Cobrança (Código de Barras)**
   - **Link oficial**: [ESP_COD_BARRAS_SIGCB_COBRANCA_CAIXA.pdf](https://www.caixa.gov.br/Downloads/cobranca-caixa/ESP_COD_BARRAS_SIGCB_COBRANCA_CAIXA.pdf)
   - **Versão e Data**: Versão atual para SIGCB, com atualizações para boletos híbridos (QR Code). Data aproximada: 2023-2024 (inclui Pix integrado).
   - **Resumo Principal**:
     - Foca na geração de boletos com código de barras no padrão Intercalado 2 de 5 (44 posições).
     - **Estrutura do Código de Barras**: Posições 1-3: Banco (104), 4: Moeda (9=Real), 5: DV Geral (Módulo 11), 6-9: Fator Vencimento (dias desde 07/10/1997), 10-19: Valor Título, 20-44: Campo Livre (Nosso Número + Agência/Código Beneficiário).
     - **Linha Digitável**: 5 campos separados por espaços, com DVs (Módulo 10 para campos 1-3, Módulo 11 para geral).
     - **Boletos Híbridos**: Integra QR Code dinâmico gerado pela CAIXA no retorno de inclusão/alteração. Permite pagamento via Pix.
     - **Diferenças SIGCB/SINCO**: SIGCB para registrados (carteira RG), SINCO para sem registro (carteira SR). Nosso Número: 17 dígitos com DV (Módulo 11, pesos 2-9).
     - **Requisitos**: Papel 75g/m², dimensões ficha compensação (95-108mm altura x 170-216mm largura). Envio de amostras para validação.
     - **Cálculo Exemplar**:
       - DV Geral: Multiplicar posições (exceto DV) por pesos 2-9 da direita para esquerda, somar, dividir por 11, subtrair resto de 11 (se >9, DV=1).
       - Fator Vencimento: Data Vencimento - 07/10/1997 (ex: 21/02/2025 = 9999).

#### 3. **Leiaute Webservice para Cobrança Bancária (Alternativa a CNAB)**
   - **Link oficial**: [WEBSERVICE-XML-COBRANCA-BANCARIA.pdf](https://www.caixa.gov.br/Downloads/cobranca-caixa/WEBSERVICE-XML-COBRANCA-BANCARIA.pdf)
   - **Versão e Data**: Versão integrada com CNAB 240/400, recomendada para boletos híbridos. Atualizada para 2024.
   - **Resumo**: Permite geração de boletos via API XML/SOAP. Retorna boleto em PDF ou dados para impressão. Integra com retorno CNAB para liquidações. Use como complemento ao CNAB para automação.

#### 4. **Manual de Transmissão de Arquivos via Internet Banking CAIXA**
   - **Link oficial**: [MANUAL_TRANSMISSAO_ARQUIVOS_COBRANCA_BANCARIA_IBC.pdf](https://www.caixa.gov.br/Downloads/cobranca-caixa/MANUAL_TRANSMISSAO_ARQUIVOS_COBRANCA_BANCARIA_IBC.pdf)
   - **Versão e Data**: Janeiro/2016 (mas ainda referenciado; verifique atualizações no portal).
   - **Resumo**: Orienta envio de remessas CNAB 240 via Internet Banking. Processamento em até 30 minutos para pré-crítica. Aplica-se a SIGCB/SINCO.

#### 5. **Padrão FEBRABAN CNAB 240 (Base para CAIXA)**
   - **Link**: [Layout Padrão Febraban 240 posições V10.9](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Layout%2520padrao%2520CNAB240%2520V%252010%252011%2520-%252021_08_2023.pdf)
   - **Versão e Data**: V10.9 (21/08/2023). A CAIXA adapta este padrão, adicionando campos específicos (ex: observações CAIXA).
   - **Resumo**: Define estrutura geral. Código Remessa/Retorno: 1=Remessa, 2=Retorno. Use para validação com manual da CAIXA.

#### Observações Gerais
- **Atualidade**: Os links são dos downloads oficiais da CAIXA. Verifique no portal da CAIXA (Empresa > Crédito e Financiamento > Serviços > Cobrança Bancária) por atualizações. Em 2025, foco em integração Pix (boletos híbridos).
