import requests 
import pandas as pd
import os
from dotenv import load_dotenv
from time import sleep


load_dotenv()
api_key=os.getenv("MY_API_KEY")

categories=['books', 'general-knowledge', 'film', 
            'music', 'musicals-and-theatres', 'television',
            'video-games', 'board-games', 'science-and-nature',
            'computers', 'mathematics', 'mythology', 
            'sports', 'geography', 'history',
            'art', 'animals', 'vehicles',
            'gadgets', 'cartoons-and-animations']


for cat in categories:
    sleep(10)
    response = requests.get(
        'https://quizbase.runriva.com/api/v1/questions/random',
        headers={'X-API-Key': api_key },
        params={ 'lang': 'pl', 
                'type': 'multiple',
                'amount':'10',
                'category': cat }
        )
    question = response.json()
    df=pd.DataFrame(question['data'])
    df=df[['text', 'correctAnswer', 'incorrectAnswers', 'category']]
    df['category']=df['category'].apply(lambda x: x.get('slug'))

    if(cat=="books"):
       questions=df
    else:
       questions=pd.concat([questions, df], axis=0)
    
questions.to_csv("questions.csv", encoding='utf-8')
print(questions.head())

