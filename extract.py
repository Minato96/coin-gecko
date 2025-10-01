import requests
from dotenv import load_dotenv
import os
import pandas as pd

def extract():
    """Extracts raw data"""
    load_dotenv()
    api = os.getenv('APIKEY')

    url = "https://api.coingecko.com/api/v3/coins/markets"
    headers = {
        'x-cg-demo-api-key':api
    }
    all_data = []
    page=1
    while True:
        params={
            'vs_currency':'usd',
            'per_page': 250,   # max allowed
            'page': page
        }

        response=requests.get(url=url,headers=headers,params=params)
        if(response.status_code!=200):
            break

        data=(response.json())
        if not data:
            break
        
        all_data.extend(data)

        page+=1

    df = pd.DataFrame(all_data)
    df.to_csv('coindata.csv',index=False)

    print('Saved',df.shape[0],'rows of data')
    print("Extraction completed")
    return df

if __name__=="__main__":
    extract()
    print('the csv file is created')