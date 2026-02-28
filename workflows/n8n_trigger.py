import requests

def send_to_n8n(data):

    webhook = "http://localhost:5678/webhook/compliance-alert"

    try:
        requests.post(webhook, json=data)
    except Exception as e:
        print("n8n connection failed:", e)