# ⚽ Football Data Lake Pipeline

Projeto de Engenharia de Dados desenvolvido para construir um pipeline de dados de futebol utilizando **Python, PySpark e AWS**, seguindo a arquitetura **Medallion (Bronze, Silver e Gold)**.

O pipeline realiza a extração de dados de partidas de futebol, processamento e transformação dos dados com PySpark, armazenamento em diferentes camadas e disponibilização dos dados na AWS para consultas analíticas utilizando Amazon Athena.

## 🏗️ Arquitetura

```text
Football API
      │
      ▼
   Python
      │
      ▼
┌─────────────┐
│   Bronze    │
│ Raw Data    │
└─────────────┘
      │
      ▼
   PySpark
      │
      ▼
┌─────────────┐
│   Silver    │
│ Clean Data  │
└─────────────┘
      │
      ▼
   PySpark
      │
      ▼
┌─────────────┐
│    Gold     │
│ Analytics   │
└─────────────┘
      │
      ▼
 Amazon S3
      │
      ▼
 AWS Glue Data Catalog
      │
      ▼
 Amazon Athena
      │
      ▼
 SQL Analytics
```

## 🛠️ Tecnologias utilizadas

- Python
- PySpark
- SQL
- Apache Parquet
- AWS S3
- AWS Glue
- AWS Athena
- AWS IAM
- Git / GitHub
- Linux / WSL

## 🥉 Bronze Layer

A camada **Bronze** contém os dados obtidos da fonte antes das principais transformações.

Essa camada representa a entrada dos dados no Data Lake e mantém os dados próximos do formato original.

## 🥈 Silver Layer

Na camada **Silver**, os dados da Bronze são processados utilizando **PySpark**.

Nesta etapa são realizadas transformações para preparar os dados das partidas para utilização analítica.

Os dados processados são armazenados em formato **Parquet**.

## 🥇 Gold Layer

A camada **Gold** contém dados agregados e preparados para análise.

Foi criada uma tabela de desempenho dos clubes contendo métricas como:

- partidas disputadas
- vitórias
- empates
- derrotas
- gols marcados
- gols sofridos
- saldo de gols
- pontos

A pontuação é calculada utilizando:

```text
Pontos = (Vitórias × 3) + Empates
```

## ☁️ AWS

Os dados processados são armazenados no **Amazon S3**, organizados de acordo com as camadas do Data Lake.

Exemplo:

```text
s3://<bucket>/
│
├── bronze/
├── silver/
└── gold/
    └── team_performance/
```

O **AWS Glue Crawler** identifica o schema dos arquivos armazenados no S3 e registra os metadados no **AWS Glue Data Catalog**.

O **Amazon Athena** utiliza esse catálogo para permitir consultas SQL diretamente sobre os arquivos Parquet armazenados no S3.

## 📊 Exemplo de consulta no Athena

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
FROM football_data.team_performance
ORDER BY points DESC, goal_difference DESC;
```

Essa consulta permite visualizar a classificação dos clubes de acordo com os dados processados pela camada Gold.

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
├── requirements.txt
├── .gitignore
└── README.md
```

### Scripts

**`extract.py`**

Responsável pela extração dos dados utilizados pelo pipeline.

**`transform_silver.py`**

Realiza o processamento e transformação dos dados da camada Bronze para a camada Silver utilizando PySpark.

**`gold_team_performance.py`**

Cria a camada Gold realizando agregações por equipe e calculando indicadores de desempenho.

**`upload_to_s3.py`**

Responsável pelo envio dos dados processados para o Amazon S3.

## 🔄 Fluxo do pipeline

```text
Extração
   ↓
Bronze
   ↓
Transformação PySpark
   ↓
Silver
   ↓
Agregações PySpark
   ↓
Gold
   ↓
Amazon S3
   ↓
AWS Glue Data Catalog
   ↓
Amazon Athena
   ↓
Consultas SQL
```

## 🔐 Segurança

As credenciais e configurações sensíveis não são armazenadas no repositório.

O acesso aos recursos AWS é controlado através do **AWS IAM**, utilizando permissões específicas para operações no bucket S3.

Arquivos locais, ambientes virtuais, dados processados e credenciais são ignorados através do `.gitignore`.

## 🎯 Objetivo do projeto

O objetivo deste projeto é aplicar conceitos utilizados em Engenharia de Dados, incluindo:

- construção de pipelines de dados;
- arquitetura Medallion;
- processamento distribuído com PySpark;
- armazenamento em formato colunar Parquet;
- construção de Data Lake no Amazon S3;
- catálogo de dados com AWS Glue;
- consultas serverless com Amazon Athena;
- gerenciamento de permissões com AWS IAM.

## 👨‍💻 Autor

**Nathan Cavalcante**

Data Engineering
