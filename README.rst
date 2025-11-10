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

**IMPORTANTE:** Em sistemas Linux modernos (Ubuntu 23+, Debian 12+), é **obrigatório** usar um ambiente virtual para evitar o erro ``externally-managed-environment``. Veja as instruções abaixo.

.. _pyboleto-installing-venv:

Instalação Recomendada (com Ambiente Virtual)
----------------------------------------------

**1. Criar e ativar um ambiente virtual:**

::

    # Instalar python3-venv se necessário
    $ sudo apt-get install python3-venv python3-full

    # Criar ambiente virtual
    $ python3 -m venv venv

    # Ativar o ambiente virtual
    $ source venv/bin/activate

    # Seu prompt mudará para (venv) indicando que está ativo

**2. Instalar o pyboleto no ambiente virtual:**

Do PyPI::

    (venv) $ pip install python3-boleto

Ou da fonte::

    (venv) $ git clone https://github.com/Trust-Code/python-boleto.git
    (venv) $ cd python-boleto
    (venv) $ pip install -e .    # modo desenvolvimento
    # ou
    (venv) $ pip install .        # instalação normal

**3. Usar o pyboleto:**

Sempre ative o ambiente virtual antes de usar::

    $ source venv/bin/activate
    (venv) $ python seu_script.py

**4. Desativar o ambiente virtual:**

::

    (venv) $ deactivate

.. _pyboleto-installing-user:

Instalação Alternativa (Diretório do Usuário)
----------------------------------------------

Se você não quer usar ambiente virtual, pode instalar no diretório do usuário::

    $ pip3 install --user python3-boleto

Ou da fonte::

    $ git clone https://github.com/Trust-Code/python-boleto.git
    $ cd python-boleto
    $ pip3 install --user .

**Nota:** Esta opção instala em ``~/.local/`` e não requer sudo.

.. _pyboleto-installing-system:

Instalação Global (Não Recomendado)
------------------------------------

Para instalar globalmente no sistema (não recomendado, pode quebrar pacotes do sistema)::

    $ pip3 install --break-system-packages python3-boleto

**⚠️ AVISO:** Usar ``--break-system-packages`` pode causar conflitos com o gerenciador de pacotes do sistema. Use apenas se você souber o que está fazendo.

.. _pyboleto-installing-pypi:

Instalação via PyPI (Simples)
------------------------------

Para instalar usando o pip (dentro de um ambiente virtual)::

    $ python3 -m venv venv
    $ source venv/bin/activate
    (venv) $ pip install python3-boleto

**Nota:** O comando ``python setup.py install`` está deprecado desde 2021.
Use sempre ``pip install .`` ao invés de executar setup.py diretamente.

.. _pyboleto-unittests:

Executando Testes
===================

Pré-requisitos para testes
---------------------------

**1. Instalar poppler-utils (para pdftohtml):**

::

    # Ubuntu/Debian
    $ sudo apt-get install poppler-utils

    # Fedora/RHEL
    $ sudo dnf install poppler-utils

    # macOS
    $ brew install poppler

.. _pdftohtml: http://poppler.freedesktop.org/

**2. Criar e ativar ambiente virtual (se ainda não tiver):**

::

    $ python3 -m venv venv
    $ source venv/bin/activate

**3. Instalar o projeto em modo desenvolvimento:**

::

    (venv) $ pip install -e .

Executando os testes
--------------------

**IMPORTANTE:** Execute todos os comandos de teste dentro do ambiente virtual ativado.

**Método 1: Usando pytest (Recomendado)**

Instale as dependências de teste::

    (venv) $ pip install pytest pytest-cov

Execute todos os testes::

    (venv) $ pytest tests/

Execute com cobertura de código::

    (venv) $ pytest --cov=pyboleto tests/

Execute um teste específico::

    (venv) $ pytest tests/test_banco_itau.py
    (venv) $ pytest tests/test_banco_bradesco.py

**Método 2: Usando unittest**

Execute todos os testes::

    (venv) $ python -m unittest discover tests/

Execute um teste específico::

    (venv) $ python -m unittest tests.test_banco_itau

**Método 3: Usando setup.py (Legado - não recomendado)**

::

    $ python setup.py test

Script de Teste Rápido
----------------------

Para testar rapidamente a geração de boletos, você pode usar os scripts de exemplo incluídos.

**Certifique-se de estar no ambiente virtual:**

::

    $ source venv/bin/activate

**Execute os scripts de exemplo:**

::

    # Gerar boleto em PDF
    (venv) $ pdf_pyboleto_sample.py

    # Gerar boleto em HTML
    (venv) $ html_pyboleto_sample.py

**Ou criar seu próprio script de teste:**

::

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

**Execute o script:**

::

    (venv) $ python test_boleto.py

O arquivo ``boleto-teste.pdf`` será gerado no diretório atual.

.. _pyboleto-license:

License
=======

Este software é licenciado sob a `New BSD License`. Veja o arquivo 
``LICENSE`` na raiz do projeto para ler o texto completo.
.. vim:tw=0:sw=4:et
