FROM python:3.11-slim

# Define diretório de trabalho
WORKDIR /app

# Instala dependências do sistema necessárias para ReportLab
RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Copia arquivos de requirements
COPY requirements.txt api-requirements.txt
RUN pip install --no-cache-dir -r api-requirements.txt

# Copia o código do pyboleto
COPY pyboleto/ /app/pyboleto/
COPY setup.py /app/

# Instala pyboleto
RUN pip install -e .

# Copia o código da API
COPY api/ /app/api/

# Expõe porta
EXPOSE 5000

# Define variáveis de ambiente
ENV FLASK_APP=api/app.py
ENV PYTHONUNBUFFERED=1

# Comando para executar
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--timeout", "120", "api.app:app"]
