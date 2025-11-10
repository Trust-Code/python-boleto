========
python-boleto - Fork mantido por Trustcode
========

.. image:: https://travis-ci.org/Trust-Code/python-boleto.svg?branch=master3
    :target: https://travis-ci.org/Trust-Code/python-boleto

.. image:: https://coveralls.io/repos/github/Trust-Code/python-boleto/badge.svg?branch=master3
    :target: https://coveralls.io/github/Trust-Code/python-boleto?branch=master3

.. image:: https://landscape.io/github/Trust-Code/python-boleto/master3/landscape.svg?style=flat
   :target: https://landscape.io/github/Trust-Code/python-boleto/master3
   :alt: Code Health

.. image:: https://badge.fury.io/py/python3-boleto.svg
  :target: https://badge.fury.io/py/python3-boleto


.. _pyboleto-synopsis:

python-boleto é um projeto python para gerar boletos de cobrança.

O projeto original pode ser encontrado aqui:
https://github.com/eduardocereto/pyboleto


.. contents::
    :local:

.. _pyboleto-implemented-bank:

Bancos implementados
=================

Você pode ajudar criando códigos para mais bancos ou imprimir e testar as implementações já existentes.

Por enquanto, são essas que temos.

 +----------------------+----------------+-----------------+------------+
 | **Banco**            | **Carteira /** | **Implementado**| **Testado**|
 |                      | **Convenio**   |                 |            |
 +======================+================+=================+============+
 | **Banco do Brasil**  | 18             | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+
 | **Banrisul**         | x              | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+
 | **Bradesco**         | 06, 03         | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+
 | **Caixa Economica**  | SR             | Yes             | No         |
 +----------------------+----------------+-----------------+------------+
 | **HSBC**             | CNR, CSB       | Yes             | No         |
 +----------------------+----------------+-----------------+------------+
 | **Itau**             | 157            | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+
 | **Itau**             | 175, 174, 178, | Yes             | No         |
 |                      | 104, 109       |                 |            |
 +----------------------+----------------+-----------------+------------+
 | **Santander**        | 102            | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+
 | **Santander**        | 101, 201       | Yes             | No         |
 +----------------------+----------------+-----------------+------------+
 | **Sicoob**           | 1              | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+
 | **Sicredi**          | 1              | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+
 | **Cecred**           | 1              | Yes             | Yes        |
 +----------------------+----------------+-----------------+------------+

.. _pyboleto-docs:

Documentation
=============


.. _pyboleto-installation:

Installation
============

.. _pyboleto-quick-start:

Quick Start - Instalação Simples
---------------------------------

**Ubuntu 24.04+ / Debian 12+: Use ambiente virtual (mais simples do que parece!)**

::

    # 1. Clonar o repositório
    $ git clone https://github.com/Trust-Code/python-boleto.git
    $ cd python-boleto

    # 2. Criar ambiente virtual (apenas uma vez)
    $ python3 -m venv venv

    # 3. Ativar ambiente virtual
    $ source venv/bin/activate

    # 4. Instalar
    (venv) $ pip install -e .

    # 5. Usar normalmente
    (venv) $ python seu_script.py

    # Sempre ative o venv antes de usar:
    $ source venv/bin/activate

**Por que venv é necessário?** Ubuntu 24.04+ bloqueia instalações de pacotes Python fora de ambientes virtuais para proteger o sistema. O ``--user`` também não funciona mais. Usar venv é a forma correta e segura.

**Desativar o venv:**

::

    (venv) $ deactivate

.. _pyboleto-installing-without-venv:

Alternativa: Instalação sem venv (requer modificação do sistema)
-----------------------------------------------------------------

**⚠️ NÃO RECOMENDADO** - Apenas se você realmente não pode usar venv.

**Opção 1: Remover proteção temporariamente**

::

    # Remover arquivo de proteção
    $ sudo rm /usr/lib/python3.*/EXTERNALLY-MANAGED

    # Agora pode usar --user
    $ pip3 install --user -e .

    # Reinstalar arquivo de proteção
    $ sudo apt install --reinstall python3-pip

**Opção 2: Forçar instalação global (pode quebrar o sistema)**

::

    $ pip3 install --break-system-packages -e .

.. _pyboleto-installing-from-pypi:

Instalação via PyPI
-------------------

Para instalar a versão estável do PyPI (dentro do venv)::

    $ python3 -m venv venv
    $ source venv/bin/activate
    (venv) $ pip install python3-boleto

**Nota:** O comando ``python setup.py install`` está deprecado desde 2021.
Use sempre ``pip install`` ao invés de executar setup.py diretamente.

.. _pyboleto-unittests:

Executando Testes
===================

Pré-requisitos
--------------

**1. Instalar poppler-utils (necessário para alguns testes):**

::

    # Ubuntu/Debian
    $ sudo apt-get install poppler-utils

    # Fedora/RHEL
    $ sudo dnf install poppler-utils

    # macOS
    $ brew install poppler

.. _pdftohtml: http://poppler.freedesktop.org/

**2. Configurar ambiente virtual e instalar projeto:**

::

    $ cd python-boleto
    $ python3 -m venv venv
    $ source venv/bin/activate
    (venv) $ pip install -e .

Executando os testes
--------------------

**Método 1: Usando pytest (Recomendado)**

::

    # Ativar venv (se ainda não estiver ativo)
    $ source venv/bin/activate

    # Instalar pytest
    (venv) $ pip install pytest pytest-cov

    # Executar todos os testes
    (venv) $ pytest tests/

    # Com cobertura de código
    (venv) $ pytest --cov=pyboleto tests/

    # Teste específico
    (venv) $ pytest tests/test_banco_sicoob.py -v

**Método 2: Usando unittest (padrão Python)**

::

    # Ativar venv
    $ source venv/bin/activate

    # Executar todos os testes
    (venv) $ python -m unittest discover tests/

    # Teste específico
    (venv) $ python -m unittest tests.test_banco_sicoob

Exemplo Completo: Gerar Boleto do Sicoob
-----------------------------------------

**1. Executar teste unitário do Sicoob:**

::

    $ cd python-boleto
    $ source venv/bin/activate
    (venv) $ python -m unittest tests.test_banco_sicoob

**2. Gerar um boleto do Sicoob em PDF:**

Crie um arquivo ``test_sicoob.py`` no diretório do projeto::

    #!/usr/bin/env python3
    # -*- coding: utf-8 -*-
    """
    Exemplo de geração de boleto Sicoob
    """
    from datetime import date
    from decimal import Decimal
    from pyboleto.bank.sicoob import BoletoSicoob
    from pyboleto.pdf import BoletoPDF

    # Criar lista de boletos
    lista_dados = []

    # Configurar dados do boleto Sicoob
    boleto = BoletoSicoob()
    boleto.carteira = '1'
    boleto.agencia_cedente = '3069'
    boleto.conta_cedente = '84725'
    boleto.codigo_beneficiario = '225'

    # Dados do cedente (quem está cobrando)
    boleto.cedente = 'Cooperativa de Crédito Exemplo LTDA'
    boleto.cedente_documento = '12.345.678/0001-90'
    boleto.cedente_endereco = 'Rua das Cooperativas, 123 - Centro - Cidade/UF'

    # Dados do sacado (quem vai pagar)
    boleto.sacado_nome = 'João da Silva'
    boleto.sacado_documento = '123.456.789-00'
    boleto.sacado_endereco = 'Rua do Cliente, 456 - Bairro - Cidade/UF - CEP: 12345-678'

    # Dados do documento
    boleto.data_vencimento = date(2025, 12, 31)
    boleto.data_documento = date(2025, 11, 10)
    boleto.data_processamento = date(2025, 11, 10)
    boleto.valor_documento = Decimal('250.00')
    boleto.nosso_numero = '3'
    boleto.numero_documento = '1001'

    # Informações adicionais
    boleto.instrucoes = [
        'Não receber após o vencimento',
        'Multa de 2% após o vencimento',
        'Juros de 0,1% ao dia'
    ]
    boleto.demonstrativo = [
        'Mensalidade ref. 11/2025',
        'Taxa de manutenção',
    ]

    lista_dados.append(boleto)

    # Gerar PDF
    pdf = BoletoPDF('boleto-sicoob.pdf')
    for boleto in lista_dados:
        pdf.drawBoleto(boleto)
        pdf.nextPage()
    pdf.save()

    print("✓ Boleto Sicoob gerado: boleto-sicoob.pdf")
    print(f"  Nosso Número: {boleto.format_nosso_numero()}")
    print(f"  Código de Barras: {boleto.barcode}")
    print(f"  Linha Digitável: {boleto.linha_digitavel}")

**3. Execute o script (com venv ativo):**

::

    $ source venv/bin/activate
    (venv) $ python test_sicoob.py

**Saída esperada:**

::

    ✓ Boleto Sicoob gerado: boleto-sicoob.pdf
      Nosso Número: 0000003-5
      Código de Barras: 75693678600000250003069030000022500000003
      Linha Digitável: 75693.30699 03000.022506 00000.035017 3 67860000025000

O arquivo ``boleto-sicoob.pdf`` será gerado no diretório atual.

**Dica:** Após ativar o venv com ``source venv/bin/activate``, você pode executar vários scripts sem precisar ativar novamente. O prompt mudará para ``(venv) $`` indicando que o ambiente está ativo.

**Testar outros bancos:**

Para testar outros bancos, substitua o import::

    # Bradesco
    from pyboleto.bank.bradesco import BoletoBradesco

    # Banco do Brasil
    from pyboleto.bank.bancodobrasil import BoletoBB

    # Itaú
    from pyboleto.bank.itau import BoletoItau

    # Santander
    from pyboleto.bank.santander import BoletoSantander

    # Sicredi
    from pyboleto.bank.sicredi import BoletoSicredi

    # Caixa
    from pyboleto.bank.caixa import BoletoCaixa

Scripts de Exemplo Prontos
---------------------------

Os scripts de exemplo estão disponíveis após a instalação::

    # Gerar boleto em PDF (exemplo multi-banco)
    $ pdf_pyboleto_sample.py

    # Gerar boleto em HTML
    $ html_pyboleto_sample.py

.. _pyboleto-license:

License
=======

Este software é licenciado sob a `New BSD License`. Veja o arquivo 
``LICENSE`` na raiz do projeto para ler o texto completo.
.. vim:tw=0:sw=4:et
