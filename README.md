# 📦 Data Pipeline com Arquitetura Medalhão (v2.0)

Este projeto implementa um pipeline de dados utilizando a arquitetura **Medallion (Bronze, Silver, Gold)** com Python.

O pipeline processa múltiplos arquivos CSV, realiza limpeza, padronização e gera métricas de negócio prontas para análise.

Toda a aplicação está **dockerizada**, permitindo execução simples sem necessidade de instalar dependências manualmente.

---

## 🧠 Arquitetura

O projeto segue o padrão de camadas:

### 🥉 Bronze (Raw Data)
- Ingestão dos dados brutos a partir de arquivos CSV
- Dados armazenados sem transformação
- Estrutura organizada por data

### 🥈 Silver (Clean Data)
- Limpeza e padronização dos dados
- Tratamento de valores nulos
- Conversão de tipos (datas, números)
- Remoção de duplicados
- Aplicação de regras específicas (ex: normalização de geolocalização)

### 🥇 Gold (Business Data)
- Criação de métricas de negócio
- Junção entre múltiplas tabelas
- Agregações e cálculos analíticos

Exemplos:
- Faturamento por pedido
- Faturamento por mês

---

## ⚙️ Tecnologias Utilizadas

- Python
- Pandas
- PyArrow (Parquet)
- PostgreSQL (infra disponível)
- Docker
- Unidecode

---

## 📂 Estrutura do Projeto

```text
etl-pipeline/
├── app/
│ ├── bronze/
│ ├── silver/
│ ├── gold/
│ ├── load/
│ ├── config/
│ └── main.py
│
├── data/
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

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
* criar o container do (PostgreSQL preparado para futuras integrações)
* instalar automaticamente todas as dependências
* executar o pipeline de dados (Bronze → Silver → Gold)

## 🔄 Fluxo do Pipeline

O pipeline segue o padrão Medallion:

1. **Bronze** → ingestão dos dados brutos (CSV)
2. **Silver** → limpeza, padronização e tratamento
3. **Gold** → geração de métricas e dados analíticos

## Para Testes

Caso queira editar o código e executar o pipeline novamente:

```bash
docker compose up --build
```

```bash
docker compose exec etl bash
```

```bash
python main.py
```