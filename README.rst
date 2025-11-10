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

Você pode instalar o pyboleto através do Python Package Index (PyPI)
ou instalando diretamente da fonte.

Para instalar usando o pip,::

    $ pip3 install python3-boleto


.. _pyboleto-installing-from-source:

Instalando da fonte (Recomendado)
--------------------------------------

**Método recomendado usando pip (substitui setup.py install):**

Clone o repositório e instale usando pip::

    $ git clone https://github.com/Trust-Code/python-boleto.git
    $ cd python-boleto
    $ pip3 install -e .

Para instalação em modo desenvolvimento (editable mode)::

    $ pip3 install -e .

Para instalação normal::

    $ pip3 install .

**Nota:** O comando ``python setup.py install`` está deprecado desde 2021.
Use sempre ``pip install .`` ao invés de executar setup.py diretamente.

.. _pyboleto-installing-from-tarball:

Instalando a partir de um tarball
--------------------------------------

Baixe a última versão do pyboleto em
http://pypi.python.org/pypi/python-boleto/

Você pode instalar utilizando::

    $ tar xvfz python-boleto-0.0.0.tar.gz
    $ cd python-boleto-0.0.0
    $ pip3 install .

.. _pyboleto-installing-from-hg:

Utilizando a versão de desenvolvimento
-----------------------------

Você pode clonar o repositório usando o seguinte comando::

    $ git clone https://github.com/Trust-Code/python-boleto.git
    $ cd python-boleto
    $ pip3 install -e .

.. _pyboleto-unittests:

Executando Testes
===================

Pré-requisitos para testes
---------------------------

Você irá precisar do `pdftohtml`_ instalado no sistema::

    # Ubuntu/Debian
    $ sudo apt-get install poppler-utils

    # Fedora/RHEL
    $ sudo dnf install poppler-utils

    # macOS
    $ brew install poppler

.. _pdftohtml: http://poppler.freedesktop.org/

Executando os testes
--------------------

**Método 1: Usando pytest (Recomendado)**

Instale as dependências de teste::

    $ pip3 install pytest pytest-cov

Execute todos os testes::

    $ pytest tests/

Execute com cobertura de código::

    $ pytest --cov=pyboleto tests/

Execute um teste específico::

    $ pytest tests/test_banco_itau.py
    $ pytest tests/test_banco_bradesco.py

**Método 2: Usando unittest**

Execute todos os testes::

    $ python3 -m unittest discover tests/

Execute um teste específico::

    $ python3 -m unittest tests.test_banco_itau

**Método 3: Usando setup.py (Legado - não recomendado)**

::

    $ python setup.py test

Script de Teste Rápido
----------------------

Para testar rapidamente a geração de boletos, você pode usar os scripts de exemplo incluídos::

    # Gerar boleto em PDF
    $ pdf_pyboleto_sample.py

    # Gerar boleto em HTML
    $ html_pyboleto_sample.py

Ou criar seu próprio script de teste::

    #!/usr/bin/env python3
    # test_boleto.py

    from datetime import date
    from decimal import Decimal
    from pyboleto.bank.bradesco import BoletoBradesco
    from pyboleto.pdf import BoletoPDF

    # Configurar dados do boleto
    lista_dados = []

    d = BoletoBradesco()
    d.carteira = '06'
    d.cedente = 'Empresa Teste LTDA'
    d.cedente_documento = '12.345.678/0001-90'
    d.cedente_endereco = 'Rua Teste, 123 - Centro - Cidade/UF'
    d.agencia_cedente = '1234'
    d.conta_cedente = '567890'
    d.nosso_numero = '12345678901'
    d.numero_documento = '12345'
    d.convenio = None
    d.sacado_nome = 'Cliente Teste'
    d.sacado_documento = '123.456.789-00'
    d.sacado_endereco = 'Rua Cliente, 456 - Bairro - Cidade/UF'
    d.valor = Decimal('100.50')
    d.valor_documento = Decimal('100.50')
    d.data_vencimento = date(2025, 12, 31)
    d.data_documento = date(2025, 11, 10)
    d.data_processamento = date(2025, 11, 10)

    lista_dados.append(d)

    # Gerar PDF
    boleto = BoletoPDF('boleto-teste.pdf')
    for i in range(len(lista_dados)):
        boleto.drawBoleto(lista_dados[i])
        boleto.nextPage()
    boleto.save()

    print("Boleto gerado: boleto-teste.pdf")

Execute o script::

    $ python3 test_boleto.py

.. _pyboleto-license:

License
=======

Este software é licenciado sob a `New BSD License`. Veja o arquivo 
``LICENSE`` na raiz do projeto para ler o texto completo.
.. vim:tw=0:sw=4:et
