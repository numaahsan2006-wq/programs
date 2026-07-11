import mysql.connector
from config import DB_config
schema_file = "schema.sql"
def setup():
    config = {
        key:value 
        for key, value in DB_config.items()
        if key != "database"
    }
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    with open(schema_file,"r",encoding="utf-8") as file:
        sql_code = file.read()
        for statement in sql_code.split(";"):
            sql = statement.strip()
            if sql:
                cursor.execute(sql)
    connection.commit()
    cursor.close()
    connection.close()
    print("Databse 'library_db' and tables created successfully")
if __name__=="__main__":
   setup()
        