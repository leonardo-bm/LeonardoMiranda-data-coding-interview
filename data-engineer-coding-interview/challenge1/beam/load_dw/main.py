
'''import sys
import logging
import load_dw

if __name__ == '__main__':
    logging.getLogger().setLevel(logging.INFO)
    load_dw.run(sys.argv) '''

import pandas as pd
import os
from sqlalchemy import create_engine


engine = create_engine('postgresql://admin:admin@localhost:5432/')
dataset_dir = 'challenge1/dataset'

files = ['nyc_airlines.csv',
         'nyc_airports.csv',
         'nyc_flights.csv',
         'nyc_planes.csv',
         'nyc_weather.csv']

for file in files:
    file_path = os.path.join(dataset_dir, file)
    table_name = file.replace('.csv', '')
    df = pd.read_csv(file_path)
    df.to_sql(table_name, engine, if_exists='replace', index=False)