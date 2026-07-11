import mysql.connector
db = mysql.connector.connect(host='localhost',username='root',password='Numa@1234',database='assgn_db',port="3306",charset="utf8") 
print(db.connection_id)
db_cursor = db.cursor()
print("DB connection has been established successfully")
import numpy as np
#create a table
# query = 'create table employee (employee_name VARCHAR(20), employee_id INT(15), employee_email VARCHAR(15), employee_salary INT(15))'
# db_cursor.execute(query)
# print(query)
#insert values
# db_cursor.execute('insert into employee(employee_name,employee_id,employee_email,employee_salary) values(%s,%s,%s,%s)',("Numa",8990,"numaahsan2006@any.com",200000))
# employees = [
#     ("Numa", 8990, "numaahsan2006@any.com", 200000),
#     ("John", 8991, "john.smith@any.com", 45000),
#     ("Ayesha", 8992, "ayesha.khan@any.com", 52000),
#     ("Rahul", 8993, "rahul.sharma@any.com", 60000),
#     ("Priya", 8994, "priya.reddy@any.com", 48000),
#     ("Arjun", 8995, "arjun.verma@any.com", 55000),
#     ("Sneha", 8996, "sneha.patel@any.com", 47000),
#     ("David", 8997, "david.jones@any.com", 72000),
#     ("Sarah", 8998, "sarah.wilson@any.com", 68000),
#     ("Ali", 8999, "ali.ahmed@any.com", 53000),
#     ("Fatima", 9000, "fatima.shaikh@any.com", 51000),
#     ("Kiran", 9001, "kiran.kumar@any.com", 49000),
#     ("Meera", 9002, "meera.nair@any.com", 58000),
#     ("Rohan", 9003, "rohan.gupta@any.com", 62000),
#     ("Neha", 9004, "neha.singh@any.com", 46000),
#     ("Vikram", 9005, "vikram.mehra@any.com", 70000),
#     ("Anjali", 9006, "anjali.jain@any.com", 56000),
#     ("Mohit", 9007, "mohit.agarwal@any.com", 64000),
#     ("Pooja", 9008, "pooja.mishra@any.com", 50000),
#     ("Aman", 9009, "aman.kapoor@any.com", 75000),
#     ("Riya", 9010, "riya.chopra@any.com", 54000)
# ]
# query = """
# INSERT INTO employee
# (employee_name, employee_id, employee_email, employee_salary)
# VALUES (%s, %s, %s, %s)
# """
# db_cursor.executemany(query, employees)
# db.commit()
query = "DELETE FROM employee WHERE employee_id IN (8990, 8996, 7690)"
db_cursor.execute(query)
db.commit()

print("First 3 rows deleted successfully.")
q1 = "select employee_salary FROM employee"
db_cursor.execute(q1)
result = db_cursor.fetchall()
print(result)

#using numpy
salary_array = np.array([row[0] for row in result])
print("Original salaries:")
print(salary_array)
#increase salary by 30 percent
increment = salary_array * 30/100
print("increment ",increment)
updated_salary = salary_array + increment
print("updated salary",updated_salary)