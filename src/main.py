import json
from utils import make_prompt
from llm import classify_ticket

def main():
    with open('./data/input.json') as file:
        data = json.load(file)

    predictions = []

    for item in data:
        text = item['text']
        prompt = make_prompt(text)

        try:
            prediction = classify_ticket(prompt)
        except Exception as e:
            prediction = {
                'category': 'undefined',
                'sentiment': 'undefined'
            }
            print('Не удалось классифицировать обращение, ошибка: ', e)
             
        predictions.append({
            'id': item['id'],
            'text': text,
            **prediction
        })
    
    with open('./data/output.json', 'w', encoding='utf-8') as file:
           json.dump(predictions, file, ensure_ascii=False) 
           # ensure_ascii false чтоб не экранировались русские символы
    
        
if __name__ == '__main__':
    main()