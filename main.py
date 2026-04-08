import csv
import json
import requests
#import load_dotenv
import os
#load_dotenv()

TOKEN = "6d5420a01f5067" #os.getenv("TOKEN")
ENRICHMENT_ENDPOINT= "https://api.ipinfo.io/lite/{}?token={}"

def read_csv(file_path: str) -> list[dict]:
    with open(file_path, newline="") as f:
        return list(csv.DictReader(f))

def enrich_ip(ip: str, token: str) -> dict:
    url = ENRICHMENT_ENDPOINT.format(ip, TOKEN)
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def main() -> None:
    orders = read_csv("sample1.csv")

    for order in orders:
        source_ip = order['source']
        try:
            response = enrich_ip(source_ip, TOKEN)
            # TODO: Add the response to the order
            order.update(response)
        except Exception as e:
            print(f"Error enriching IP {source_ip}: {e}")
            response = {}
    
    print(orders)
    with open('solution.json', 'w') as f:
        json.dump(orders, f, indent=4)



if __name__ == "__main__":
    main()
