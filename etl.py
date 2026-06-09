import pandas as pd
import sqlite3

print("Extracting the Data..")
df = pd.read_csv('Top 500 Movies Ranked by Combined Critics and Audience Scores.csv')
print(len(df))


print("Transforming Data..")
df=df.dropna()
df=df.drop_duplicates()
print(len(df))

print("Loading Data..")
conn = sqlite3.connect('movies.db')
df.to_sql ('movies_data', conn, if_exists = 'replace')
conn.close()
print("Done Data Loaded into movies.db")