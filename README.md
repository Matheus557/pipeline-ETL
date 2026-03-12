# Pipeline ETL com Python v1.0

Este projeto implementa um pipeline simples de **ETL (Extract, Transform, Load)** utilizando Python.

O pipeline lê um conjunto de dados em formato CSV, realiza transformações e carrega os dados em um banco **PostgreSQL**.
Toda a aplicação está **dockerizada**, portanto não é necessário instalar dependências manualmente.

## Tecnologias Utilizadas

* Python
* Pandas
* SQLAlchemy
* PostgreSQL
* Unidecode
* Docker

## Como Executar

1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

2. Entre na pasta do projeto

```bash
cd seu-repositorio
```

3. Construa e execute os containers

```bash
docker compose up --build
```

O Docker irá:

* criar o container da aplicação
* criar o container do PostgreSQL
* instalar automaticamente todas as dependências
* executar o pipeline ETL

## Etapas do Pipeline

**Extract (Extração)**
Lê os dados de um arquivo CSV.

**Transform (Transformação)**

* Limpa e padroniza os dados
* Trata valores ausentes
* Remove registros duplicados

**Load (Carga)**
Carrega os dados processados no banco **PostgreSQL**.

## Para Testes

Caso queira editar o código e executar o pipeline novamente:

1. Abra o arquivo `Dockerfile`
2. Comente a linha abaixo:

```
CMD ["python", "app/main.py"]
```

3. E descomente a linha:

```
CMD ["tail", "-f", "/dev/null"]
```

Isso manterá o container em execução sem rodar o pipeline automaticamente.

Depois disso, execute o pipeline manualmente com o comando:

```bash
docker compose exec etl python app/main.py
```
