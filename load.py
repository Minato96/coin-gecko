from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv
from extract import extract
from transform import transform

def load(data):
    """Load data into postgresql"""
    load_dotenv()
    key=os.getenv("PASS")

    engine =  create_engine("postgresql+psycopg2://postgres:"+key+"@localhost:5432/coingecko")
    # data=pd.DataFrame(data)
    data.to_sql(
        "Market data",
        engine,
        if_exists="replace",
        index=False,
        method="multi",
        chunksize=1000
    )

if __name__=="__main__":
    # raw=extract()
    raw=pd.read_csv('coindata.csv')

    clean=transform(data=raw)
    load(data=clean)