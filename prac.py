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
#ADD TIME INTERVALS INSTEAD OF KWH
df.rename(columns={"kWh_1":"00:00", "kWh_2":"00:30", "kWh_3":"01:00", "kWh_4":"01:30",
                   "kWh_5":"02:00", "kWh_6":"02:30", "kWh_7":"03:00", "kWh_8":"03:30",
                   "kWh_9":"04:00", "kWh_10":"04:30", "kWh_11":"05:00", "kWh_12":"05:30",
                   "kWh_13":"06:00", "kWh_14":"06:30", "kWh_15":"07:00", "kWh_16":"07:30",
                   "kWh_17":"08:00", "kWh_18":"08:30", "kWh_19":"09:00", "kWh_20":"09:30",
                   "kWh_21":"10:00", "kWh_22":"10:30", "kWh_23":"11:00", "kWh_24":"11:30",
                   "kWh_25":"12:00", "kWh_26":"12:30", "kWh_27":"13:00", "kWh_28":"13:30",
                   "kWh_29":"14:00", "kWh_30":"14:30", "kWh_31":"15:00", "kWh_32":"15:30",
                   "kWh_33":"16:00", "kWh_34":"16:30", "kWh_35":"17:00", "kWh_36":"17:30",
                   "kWh_37":"18:00", "kWh_38":"18:30", "kWh_39":"19:00", "kWh_40":"19:30",
                   "kWh_41":"20:00", "kWh_42":"20:30", "kWh_43":"21:00", "kWh_44":"21:30",
                   "kWh_45":"22:00", "kWh_46":"22:30", "kWh_47":"23:00", "kWh_48":"23:30"}, inplace=True)
for index, rows in df.iterrows():
    row=df.iloc[index, 3:]
    row_json=json.dumps(dict(row))
    mpan=rows['MPAN']
    cons_date=rows['ConsumptionDate']
    script=f"INSERT INTO elec(MPAN, ConsumptionDate, Consumption) VALUES (\'{mpan}\', \'{cons_date}\', \'{row_json}\')"
    cursor.execute(script)
    #print(script)
    print("Inserted Row")

    
#cursor.execute("SELECT * from elec")
#for item in (cursor.fetchall()):
    #print(item)
conn.commit()
cursor.close()
conn.close()

#print(row_json)