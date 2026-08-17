from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, sum as spark_sum, count


spark = (
    SparkSession.builder
    .appName("FootballGoldTeamPerformance")
    .getOrCreate()
)


silver_path = "data/silver/matches"

df = spark.read.parquet(silver_path)

# Considera apenas partidas finalizadas
df = df.filter(col("status") == "FINISHED")


home = df.select(
    col("home_team_id").alias("team_id"),
    col("home_team").alias("team"),
    col("home_score").alias("goals_for"),
    col("away_score").alias("goals_against"),
    when(col("winner") == "HOME_TEAM", 1).otherwise(0).alias("wins"),
    when(col("winner") == "DRAW", 1).otherwise(0).alias("draws"),
    when(col("winner") == "AWAY_TEAM", 1).otherwise(0).alias("losses"),
)


away = df.select(
    col("away_team_id").alias("team_id"),
    col("away_team").alias("team"),
    col("away_score").alias("goals_for"),
    col("home_score").alias("goals_against"),
    when(col("winner") == "AWAY_TEAM", 1).otherwise(0).alias("wins"),
    when(col("winner") == "DRAW", 1).otherwise(0).alias("draws"),
    when(col("winner") == "HOME_TEAM", 1).otherwise(0).alias("losses"),
)


matches = home.unionByName(away)


gold_df = (
    matches
    .groupBy("team_id", "team")
    .agg(
        count("*").alias("matches"),
        spark_sum("wins").alias("wins"),
        spark_sum("draws").alias("draws"),
        spark_sum("losses").alias("losses"),
        spark_sum("goals_for").alias("goals_for"),
        spark_sum("goals_against").alias("goals_against"),
    )
)


gold_df = (
    gold_df
    .withColumn(
        "goal_difference",
        col("goals_for") - col("goals_against")
    )
    .withColumn(
        "points",
        col("wins") * 3 + col("draws")
    )
)


gold_df.orderBy(
    col("points").desc(),
    col("goal_difference").desc()
).show(20, truncate=False)


output_path = "data/gold/team_performance"

gold_df.write \
    .mode("overwrite") \
    .parquet(output_path)


print(f"Gold salva em: {output_path}")


spark.stop()