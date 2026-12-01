import os
import requests

API_KEY = os.environ["IBM_API_KEY"]
DEPLOYMENT_URL = os.environ["IBM_DEPLOYMENT_URL"]

def get_token():
    r = requests.post(
        "https://iam.cloud.ibm.com/identity/token",
        data={"apikey": API_KEY,
              "grant_type": "urn:ibm:params:oauth:grant-type:apikey"},
    )
    r.raise_for_status()
    return r.json()["access_token"]

def predict(values):
    payload = {
        "input_data": [{
            "fields": ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"],
            "values": [values],
        }]
    }
    r = requests.post(
        DEPLOYMENT_URL,
        json=payload,
        headers={"Authorization": f"Bearer {get_token()}"},
    )
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    print(predict([90, 42, 43, 20.8, 82.0, 6.5, 202.9]))