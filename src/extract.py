import os
import requests
import json
from dotenv import load_dotenv
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("FUTEBOL_API_KEY")

url="https://api.football-data.org/v4/competitions/BSA/matches"

headers = {
    "X-Auth-Token": api_key
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    os.makedirs("data/bronze",exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    file_path = f"data/bronze/matches_{timestamp}.json"
    
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )
        print(f"extração concluida!")
        print(f"arquivo salvo em{file_path}")

else:
    print(f"ERRO na API:{response.status_code}")
    print(response.text)        