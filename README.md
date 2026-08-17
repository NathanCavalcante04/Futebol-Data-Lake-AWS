# ⚽ Futebol Data Lake - AWS

Projeto de Engenharia de Dados desenvolvido para construir um pipeline de dados de futebol utilizando **Python, PySpark e serviços da AWS**.

O projeto implementa uma arquitetura de Data Lake seguindo o conceito de **Medallion Architecture (Bronze, Silver e Gold)**, desde a extração dos dados até a disponibilização para consultas SQL no Amazon Athena.

---

## 🏗️ Arquitetura

O pipeline segue o seguinte fluxo:

**Fonte de Dados → Python → Bronze → PySpark → Silver → PySpark → Gold → Amazon S3 → AWS Glue → Amazon Athena**

![Arquitetura do Pipeline](docs/arquitetura-pipeline.png)

### 🥉 Bronze

Camada responsável pelo armazenamento dos dados brutos extraídos da fonte.

Os dados são preservados com o mínimo de transformação possível.

### 🥈 Silver

Os dados da camada Bronze são processados utilizando **PySpark**, realizando limpeza e transformação para gerar dados mais estruturados e preparados para análise.

### 🥇 Gold

A camada Gold contém dados agregados e preparados para consumo analítico.

Neste projeto foi criada uma tabela de desempenho dos clubes contendo métricas como:

- Partidas
- Vitórias
- Empates
- Derrotas
- Gols marcados
- Gols sofridos
- Saldo de gols
- Pontos

---

## ☁️ Arquitetura na AWS

Os dados processados são armazenados no **Amazon S3** seguindo a separação:

```text
s3://bucket/
├── bronze/
├── silver/
├── gold/
└── athena-results/
```

O **AWS Glue Crawler** identifica os arquivos armazenados no S3 e registra suas estruturas no **AWS Glue Data Catalog**.

Com os dados catalogados, o **Amazon Athena** permite realizar consultas SQL diretamente sobre os arquivos armazenados no Data Lake.

---

## 🛠️ Tecnologias utilizadas

- Python
- PySpark
- SQL
- Apache Parquet
- Amazon S3
- AWS Glue
- AWS Glue Data Catalog
- Amazon Athena
- Git
- GitHub
- Linux / WSL

---

## 📁 Estrutura do projeto

```text
ProjetoFutebol/
│
├── src/
│   ├── extract.py
│   ├── transform_silver.py
│   ├── gold_team_performance.py
│   └── upload_to_s3.py
│
├── docs/
│   └── arquitetura-pipeline.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📊 Transformação Gold

A camada Gold utiliza PySpark para consolidar o desempenho de cada equipe.

Exemplo das métricas geradas:

| Métrica | Descrição |
|---|---|
| `matches` | Partidas disputadas |
| `wins` | Vitórias |
| `draws` | Empates |
| `losses` | Derrotas |
| `goals_for` | Gols marcados |
| `goals_against` | Gols sofridos |
| `goal_difference` | Saldo de gols |
| `points` | Pontuação calculada |

A pontuação é calculada utilizando:

```text
Pontos = (Vitórias × 3) + Empates
```

---

## 🔎 Consultas com Amazon Athena

Após o processamento e catalogação dos dados, é possível consultar a camada Gold utilizando SQL no Amazon Athena.

Exemplo:

```sql
SELECT
    team,
    matches,
    wins,
    draws,
    losses,
    goals_for,
    goals_against,
    goal_difference,
    points
FROM team_performance
ORDER BY points DESC, goal_difference DESC;
```

---

## ▶️ Executando o projeto

Clone o repositório:

```bash
git clone https://github.com/NathanCavalcante04/Futebol-Data-Lake-AWS.git
```

Entre na pasta:

```bash
cd Futebol-Data-Lake-AWS
```

Crie um ambiente virtual:

```bash
python3 -m venv venv-spark
```

Ative o ambiente:

```bash
source venv-spark/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute as etapas do pipeline:

```bash
python src/extract.py
```

```bash
python src/transform_silver.py
```

```bash
python src/gold_team_performance.py
```

---

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de aplicar conceitos utilizados em **Engenharia de Dados**, incluindo:

- Construção de pipelines de dados
- Arquitetura Bronze, Silver e Gold
- Processamento distribuído com PySpark
- Armazenamento de dados em formato Parquet
- Construção de Data Lake no Amazon S3
- Catalogação de dados com AWS Glue
- Consultas analíticas utilizando SQL e Amazon Athena
- Integração entre processamento local e serviços de nuvem

---

## 🚀 Possíveis evoluções

Como próximos passos, o projeto pode evoluir com:

- Orquestração automática do pipeline
- AWS Step Functions ou Apache Airflow
- Particionamento dos dados no S3
- Testes de qualidade dos dados
- Monitoramento do pipeline
- Dashboard para visualização dos resultados

---

## 👨‍💻 Autor

**Nathan Cavalcante**

Engenharia de Dados

GitHub: NathanCavalcante04
