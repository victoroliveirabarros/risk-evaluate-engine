FROM python:3.13-slim

# Define o diretório de trabalho
WORKDIR /app

# Instala dependências essenciais do sistema
RUN apt-get update && apt-get install -y \
    bash \
    build-essential \
    curl \
 && rm -rf /var/lib/apt/lists/*

# Instala Poetry
RUN pip install --upgrade pip poetry

# Copia arquivos de dependência do projeto
COPY pyproject.toml poetry.lock ./

# Configura Poetry para não criar virtualenv e instala apenas dependências de produção
RUN poetry config virtualenvs.create false \
 && poetry install --no-interaction --no-ansi --without dev

# Copia o restante da aplicação
COPY . .

# Torna o script de inicialização executável
COPY start.sh /usr/local/bin/start.sh
RUN chmod +x /usr/local/bin/start.sh

# Expõe a porta que a API irá rodar
EXPOSE 8070

# Define o entrypoint
ENTRYPOINT ["start.sh"]