import requests

API_URL = "https://api-inference.huggingface.co/models/distilbert-base-uncased-finetuned-sst-2-english"
headers = {"Authorization": "Bearer hf_FAKBQtvtEcqEitOcdusFeKZXOeJpXjC"}

def classify_text(text):
    payload = {"inputs": text}
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

while True:
    user_input = input("Enter text to analyze sentiment or type 'q' to quit: ")
    if user_input.lower() == 'q':
        break
    result = classify_text(user_input)
    print(result)

