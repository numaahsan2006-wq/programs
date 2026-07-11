# dictdata = {'patient_name':'John','patient_id':16111,'patient_history':'Nil','patient_age':56}
# this can be one way of defining but the more efficient way is a list of dictionaries
listofdata = [
{'patient_name':'John','patient_id':16111,'patient_history':'Nil','patient_age':56},
{'patient_name':'John','patient_id':16111,'patient_history':'Nil','patient_age':56},
{'patient_name':'Alice','patient_id':16112,'patient_history':'Diabetes','patient_age':48},
{'patient_name':'Michael','patient_id':16113,'patient_history':'Hypertension','patient_age':62},
{'patient_name':'Sophia','patient_id':16114,'patient_history':'Asthma','patient_age':29},
{'patient_name':'David','patient_id':16115,'patient_history':'Migraine','patient_age':35},
{'patient_name':'Emma','patient_id':16116,'patient_history':'Heart Disease','patient_age':67},
{'patient_name':'Daniel','patient_id':16117,'patient_history':'Fracture','patient_age':41},
{'patient_name':'Olivia','patient_id':16118,'patient_history':'Thyroid','patient_age':39},
{'patient_name':'James','patient_id':16119,'patient_history':'Kidney Stones','patient_age':53},
{'patient_name':'Ava','patient_id':16120,'patient_history':'Nil','patient_age':24},
{'patient_name':'William','patient_id':16121,'patient_history':'Arthritis','patient_age':71},
{'patient_name':'Mia','patient_id':16122,'patient_history':'Anemia','patient_age':33},
{'patient_name':'Benjamin','patient_id':16123,'patient_history':'Allergy','patient_age':27},
{'patient_name':'Charlotte','patient_id':16124,'patient_history':'Pneumonia','patient_age':44},
{'patient_name':'Lucas','patient_id':16125,'patient_history':'Ulcer','patient_age':50},
{'patient_name':'Amelia','patient_id':16126,'patient_history':'Tuberculosis','patient_age':58},
{'patient_name':'Henry','patient_id':16127,'patient_history':'High Cholesterol','patient_age':60},
{'patient_name':'Evelyn','patient_id':16128,'patient_history':'Bronchitis','patient_age':37},
{'patient_name':'Alexander','patient_id':16129,'patient_history':'Liver Disease','patient_age':55},
{'patient_name':'Harper','patient_id':16130,'patient_history':'Nil','patient_age':31}
]
# import mysql.connector
# db = mysql.connector.connect(host='localhost',username='root',password='Numa@1234',database='txt_db',port="3306",charset="utf8") 
# print(db.connection_id)
# db_cursor = db.cursor()
# print("DB connection has been established successfully")
# import pandas as pd
# import csv
# try:
#     with open("filedata.csv","r") as file:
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