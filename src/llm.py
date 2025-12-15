import requests
import json

api_url = 'http://localhost:11434/api/generate'
model_name = 'qwen2.5:7b'


def classify_ticket(prompt='как дела?'):
    data = {
        'model': model_name,
        'prompt': prompt,
        'stream': False,
        'timeout': 1000
    }

    response = requests.post(api_url, json=data).json()['response']
    
    return json.loads(response) # чтоб при выгрузке в файл не было \n символов


# curl localhost:11434/api/generate -d '{"model": "qwen2.5:7b", "prompt": "test", "stream: false}'