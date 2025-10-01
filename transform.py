import pandas as pd
import numpy as np
from extract import extract

def transform(data):
    """Cleans raw data into processed data"""
    data.dropna(subset=['symbol','fully_diluted_valuation','atl','total_supply'],inplace=True)

    data.drop(columns=['roi'],inplace=True)

    data['ath_date'] = pd.to_datetime(data['ath_date'],errors='coerce',utc=True)
    data['atl_date'] = pd.to_datetime(data['atl_date'],errors='coerce',utc=True)
    data['last_updated'] = pd.to_datetime(data['last_updated'],errors='coerce',utc=True)

    cols = ['high_24h','low_24h','price_change_24h','price_change_percentage_24h','market_cap_change_24h','market_cap_change_percentage_24h','max_supply']
    for col in cols:
        data[col] = pd.to_numeric(data[col], errors='coerce')
    
    print("transform completed")
    return data

if __name__=='__main__':
    data=extract()
    data=transform(data=data)
