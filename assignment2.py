import mysql.connector
db = mysql.connector.connect(host='localhost',username='root',password='Numa@1234',database='assgn_db',port="3306",charset="utf8") 
print(db.connection_id)
db_cursor = db.cursor()
print("DB connection has been established successfully")
#create a table
# query = 'create table patient (patient_name VARCHAR(20), patient_id INT(15), patient_history VARCHAR(15), patient_allergies VARCHAR(15), patient_disabilities VARCHAR(15))'
# db_cursor.execute(query)
#print(query)
#insert values
# db_cursor.execute('insert into patient(patient_name,patient_id,patient_history,patient_allergies,patient_disabilities) values(%s,%s,%s,%s,%s)',("Numa",8990,"tachycardia","penicillin","no"))
# db_cursor.execute('insert into patient(patient_name,patient_id,patient_history,patient_allergies,patient_disabilities) values(%s,%s,%s,%s,%s)',("John",8996,"brain stroke","amoxcillin","paralysis(left)"))
# db_cursor.execute('insert into patient(patient_name,patient_id,patient_history,patient_allergies,patient_disabilities) values(%s,%s,%s,%s,%s)',("Dory",7690,"heart attacks","no","no"))
# db.commit()
#alter table
# query = 'alter table patient add column patient_age INT'
# db_cursor.execute(query)
#update table
# q1 = 'update patient set patient_age = 30'
# db_cursor.execute(q1)
# db.commit() 
q2 = 'select * from patient'
db_cursor.execute(q2)
rows = db_cursor.fetchall()
for row in rows:
     print(row)
#open a file
# try:
#     with open("assignment2.csv","r") as file:
#         file_contents = file.read()
#         print(f"File Contents {file_contents}")
# except FileNotFoundError:
#     print("File not found")
# except Exception as e:
#     print("An error occured",e)
# finally:
#     if file is not None:
#         file.close()
#         print("FIle closed successfully")
import csv

with open("assignment2.csv", "w", newline="") as anything:
    writer = csv.writer(anything)

    columns = [i[0] for i in db_cursor.description]
    writer.writerow(columns)
    writer.writerows(rows)
    print("CSV file is created successfully")