import boto3
from pathlib import Path 


BUCKET_NAME ="nathan-football-data-lake-2026"

bronze_path = Path("data/bronze")

files= list(bronze_path.glob("matches_*.json"))

if not files:
    raise FileNotFoundError("Nenhum arquivo encontrado em data/bronze")


latest_file = max(files, key=lambda file:file.stat().st_mtime)

s3_key = f"bronze/matches/{latest_file.name}"

s3=boto3.client("s3")

s3.upload_file(
    str(latest_file),
    BUCKET_NAME,
    s3_key
)

print("Updload concluido com sucesso!")
print(f"Arquivo local:{latest_file}")
print(f"destino:s3///{BUCKET_NAME} {s3_key}")