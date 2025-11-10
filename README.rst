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

Quick Start - Instalação Local (Recomendado)
---------------------------------------------

**Instalação rápida no diretório do usuário (sem sudo, sem venv):**

::

    # Clonar o repositório
    $ git clone https://github.com/Trust-Code/python-boleto.git
    $ cd python-boleto

    # Instalar localmente em ~/.local/
    $ pip3 install --user -e .

    # Testar a instalação
    $ python3 -c "import pyboleto; print('pyboleto instalado com sucesso!')"

**Nota:** Esta instalação coloca os arquivos em ``~/.local/lib/python3.X/site-packages/`` e os scripts em ``~/.local/bin/``. Não requer permissões de root.

.. _pyboleto-installing-from-pypi:

Instalação via PyPI
-------------------

Para instalar a versão estável do PyPI::

    $ pip3 install --user python3-boleto

.. _pyboleto-installing-venv:

Instalação com Ambiente Virtual (Opcional)
-------------------------------------------

Se você preferir isolar as dependências em um ambiente virtual::

    # Instalar python3-venv se necessário
    $ sudo apt-get install python3-venv python3-full

    # Criar e ativar ambiente virtual
    $ python3 -m venv venv
    $ source venv/bin/activate

    # Instalar o pyboleto
    (venv) $ pip install -e .

    # Para desativar o ambiente virtual
    (venv) $ deactivate

.. _pyboleto-installing-system:

Instalação Global (Não Recomendado)
------------------------------------

**⚠️ Apenas para sistemas que permitem:** Em Ubuntu 23+ você receberá erro ``externally-managed-environment``. Use ``--user`` ao invés.

Para instalar globalmente (requer sudo)::

    $ sudo pip3 install --break-system-packages .

**Nota:** O comando ``python setup.py install`` está deprecado desde 2021.
Use sempre ``pip install`` ao invés de executar setup.py diretamente.

.. _pyboleto-unittests:

Executando Testes
===================

Pré-requisitos para testes
---------------------------

**Instalar poppler-utils (necessário para alguns testes):**

::

    # Ubuntu/Debian
    $ sudo apt-get install poppler-utils

    # Fedora/RHEL
    $ sudo dnf install poppler-utils

    # macOS
    $ brew install poppler

.. _pdftohtml: http://poppler.freedesktop.org/

**Instalar o projeto em modo desenvolvimento (se ainda não instalou):**

::

    $ cd python-boleto
    $ pip3 install --user -e .

Executando os testes
--------------------

**Método 1: Usando pytest (Recomendado)**

Instale pytest::

    $ pip3 install --user pytest pytest-cov

Execute todos os testes::

    $ pytest tests/

Execute com cobertura de código::

    $ pytest --cov=pyboleto tests/

Execute um teste específico::

    $ pytest tests/test_banco_itau.py
    $ pytest tests/test_banco_bradesco.py
    $ pytest tests/test_banco_sicoob.py

**Método 2: Usando unittest (padrão Python)**

Execute todos os testes::

    $ python3 -m unittest discover tests/

Execute um teste específico::

    $ python3 -m unittest tests.test_banco_itau
    $ python3 -m unittest tests.test_banco_sicoob

Exemplo: Teste do Banco Sicoob
------------------------------

**Executar teste unitário do Sicoob:**

::

    $ cd python-boleto
    $ python3 -m unittest tests.test_banco_sicoob

    # Ou com pytest
    $ pytest tests/test_banco_sicoob.py -v

**Gerar um boleto do Sicoob em PDF:**

Crie um arquivo ``test_sicoob.py``::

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

**Execute o script:**

::

    $ python3 test_sicoob.py

**Saída esperada:**

::

    ✓ Boleto Sicoob gerado: boleto-sicoob.pdf
      Nosso Número: 0000003-5
      Código de Barras: 75693678600000250003069030000022500000003
      Linha Digitável: 75693.30699 03000.022506 00000.035017 3 67860000025000

O arquivo ``boleto-sicoob.pdf`` será gerado no diretório atual.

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
