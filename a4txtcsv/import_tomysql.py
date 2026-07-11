
import pandas as pd
import mysql.connector
db = mysql.connector.connect(host='localhost',username='root',password='Numa@1234',database='txt_db',port="3306",charset="utf8") 
print(db.connection_id)
db_cursor = db.cursor()
print("DB connection has been established successfully")
df = pd.read_csv("try_csv.csv")
print(df)

# db_cursor.execute ('insert into patients (patient_name, patient_id, patient_history, patient_age) values (%s, %s, %s, %s)')
# db.commit()
query = 'alter table patients modify patient_history VARCHAR(100)'
db_cursor.execute(query)
query = """
INSERT INTO patients
(patient_name, patient_id, patient_history, patient_age)
VALUES (%s, %s, %s, %s)
"""

# Insert every row
for index, row in df.iterrows():
    values = (
        row["patient_name"],
        int(row["patient_id"]),
        row["patient_history"],
        int(row["patient_age"])
    )

    db_cursor.execute(query, values)

db.commit()

print(db_cursor.rowcount, "record(s) inserted successfully.")

db_cursor.close()
db.close()
