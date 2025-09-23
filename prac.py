import pandas as pd
import psycopg2
import json

conn = psycopg2.connect(database="prac",
                        host="localhost",
                        user="postgres",
                        password="postgres",
                        port="5432")

cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS elec")
cursor.execute("CREATE TABLE if not exists elec(MPAN varchar(256), ConsumptionDate DATE, Consumption JSONB, PRIMARY KEY (MPAN, ConsumptionDate))")
df=pd.read_csv("Speedy_Hire_fulldata 1.csv")
for index, rows in df.iterrows():
    row=df.iloc[index, 3:]
    row_json=json.dumps(dict(row))
    mpan=rows['MPAN']
    cons_date=rows['ConsumptionDate']
    script=f"INSERT INTO elec(MPAN, ConsumptionDate, Consumption) VALUES (\'{mpan}\', \'{cons_date}\', \'{row_json}\')"
    cursor.execute(script)
    #print(script)
    print("Inserted Row")

conn.commit()
cursor.close()
conn.close()

#print(row_json)