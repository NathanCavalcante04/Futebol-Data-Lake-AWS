import glob
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, explode, to_timestamp


spark = (
    SparkSession.builder
    .appName("FootballSilverTransformation")
    .getOrCreate()
)

bronze_files = glob.glob("data/bronze/matches_*.json")

if not bronze_files:
    raise FileNotFoundError("Nenhum arquivo encontrado em data/bronze")

input_path = max(bronze_files, key=os.path.getmtime)

print(f"Bronze utilizado: {input_path}")

df = spark.read.option("multiLine", "true").json(input_path)

df.printSchema()

print("Colunas:")
print(df.columns)

df.select("matches").show(1, truncate=True)

from pyspark.sql.functions import col, explode

matches_df = df.select(
    explode("matches").alias("match")
)

silver_df = matches_df.select(
    col("match.id").alias("match_id"),
    col("match.season.id").alias("season_id"),
    col("match.matchday").alias("matchday"),
    col("match.utcDate").alias("utc_date"),
    col("match.status").alias("status"),
    col("match.homeTeam.id").alias("home_team_id"),
    col("match.homeTeam.name").alias("home_team"),
    col("match.awayTeam.id").alias("away_team_id"),
    col("match.awayTeam.name").alias("away_team"),
    col("match.score.fullTime.home").alias("home_score"),
    col("match.score.fullTime.away").alias("away_score"),
    col("match.score.winner").alias("winner")
)
silver_df = silver_df.withColumn(
    "utc_date",
    to_timestamp(col("utc_date"))
)

silver_df = silver_df.dropDuplicates(["match_id"])

output_path = "data/silver/matches"

silver_df.write \
    .mode("overwrite") \
    .parquet(output_path)

print(f"Silver salva em: {output_path}")

silver_df.show(20, truncate=False)
silver_df.printSchema()
