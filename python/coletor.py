import requests
import json
import time
from datetime import datetime

def coletar_dados():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": "bitcoin,ethereum",
        "order": "market_cap_desc",
        "per_page": 2,
        "page": 1,
        "sparkline": False
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        dados = response.json()

        registros = []
        for item in dados:
            registros.append({
                "timestamp": datetime.utcnow().isoformat(),
                "id": item["id"],
                "symbol": item["symbol"],
                "name": item["name"],
                "current_price": item["current_price"],
                "market_cap": item["market_cap"],
                "total_volume": item["total_volume"]
            })

        with open("crypto_data.json", "a") as f:
            for registro in registros:
                f.write(json.dumps(registro) + "\n")

        print("Dados coletados e salvos com sucesso!")

    except requests.exceptions.RequestException as e:
        print(f"Erro na coleta: {e}")

if __name__ == "__main__":
    while True:
        coletar_dados()
        time.sleep(60)