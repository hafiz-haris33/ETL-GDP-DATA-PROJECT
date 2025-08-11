# Code for ETL operations on Country-GDP data

# Importing the required libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime

# Function definitions for ETL operations
def extract(url, table_attribs):
    page = requests.get(url).text
    data = BeautifulSoup(page, 'html.parser')
    df = pd.DataFrame(columns=table_attribs)
    tables = data.find_all('tbody')
    rows = tables[2].find_all('tr')
    for row in rows:
        col = row.find_all('td')
        if len(col)!=0:
            if col[0].find('a') is not None and '—' not in col[2]:
                data_dict = {'Country':col[0].a.contents[0], 'GDP_USD_millions':col[2].contents[0]}
                df1 = pd.DataFrame(data_dict, index=[0])
                df = pd.concat([df, df1], ignore_index=True)
    return df

def transform(df):
    GDP_list = df['GDP_USD_millions'].tolist()
    GDP_list = [float("".join(x.split(','))) for x in GDP_list]
    GDP_list = [np.round(x/1000, 2) for x in GDP_list]
    df['GDP_USD_millions'] = GDP_list
    df = df.rename(columns={'GDP_USD_millions':'GDP_USD_billions'})
    return df

def load_to_csv(df, csv_path):
    df.to_csv(csv_path)
    ''' This function saves the final dataframe as a `CSV` file 
    in the provided path. Function returns nothing.'''

def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)
    ''' This function saves the final dataframe as a database table
    with the provided name. Function returns nothing.'''

def run_query(query_statement, sql_connection):
    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)
    ''' This function runs the stated query on the database table and
    prints the output on the terminal. Function returns nothing. '''

def log_progress(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open(log_file, 'a') as f:
        f.write(f"{timestamp} : {message}\n")
    ''' This function logs the mentioned message at a given stage of the code execution to a log file. Function returns nothing'''


# Declaring the required variables for the ETL process
url = 'https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29'
table_attribs = ['Country', 'GDP_USD_millions']
db_name = 'World_Economies.db'
table_name = 'Countries_by_GDP'
csv_path = 'Countries_by_GDP.csv'
log_file = 'etl_project_log.txt'

# Function calls to execute the ETL process and log progress
log_progress("Preliminaries complete. Initiating ETL process.")
df = extract(url, table_attribs)
log_progress("Data extraction complete. Initiating transformation.")
df = transform(df)
log_progress("Data transformation complete. Initiating loading to CSV.")
load_to_csv(df, csv_path)
log_progress("Data saved to CSV file.")
conn = sqlite3.connect(db_name)
log_progress("SQL Connection initiated.")
load_to_db(df, conn, table_name)
log_progress("	Data loaded to Database as table. Running the query.")
query_statement = f"SELECT * from {table_name} WHERE GDP_USD_billions >= 100"
run_query(query_statement, conn)
log_progress("Process Complete.")
conn.close()
log_progress("Server Connection closed")
