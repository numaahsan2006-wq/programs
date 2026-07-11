import mysql.connector
from mysql.connector import Error
from config import DB_config
def get_connection():
    return mysql.connector.connect(**DB_config)
def dict_cursor(connection):
    return connection.cursor(dictionary=True)
#read
def get_all_categories():
    connection = get_connection()
    try:
        cursor = dict_cursor(connection)
        cursor.execute(
            """
            Select id, categoryname
            from category
            order by categoryname
            """
            
        )
        categories = cursor.fetchall()
        return categories
    finally:
        connection.close()
        
def get_category_by_id(category_id):
    connection = get_connection()
    try:
        cursor = dict_cursor(connection)
        cursor.execute(
            """
            select id, categoryname
            from category
            where id = %s
            """,
            (category_id,),
            
        )
        return cursor.fetchone()
    finally:
        connection.close()
        
#create
def create_category(categoryname):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            Insert into category (categoryname)
            values(%s)
            """,
            (categoryname,),
            
        )
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()
        
#update
def update_category(category_id, categoryname):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            Update category
            set categoryname = %s
            where id = %s
            """,
            (categoryname,category_id),
            
        )
        connection.commit()
        return cursor.rowcount >0
    finally:
        connection.close()
        
#delete
def delete_category(category_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
        """
        Delete from category 
        where id = %s
        """,
        (category_id,),
        
        )
        
        connection.commit()
    
        return cursor.rowcount >0
    except Error:
        connection.rollback()
        raise
    finally:
        connection.close()
    
    # --- Book queries ---


def get_all_books():
    conn = get_connection()

    try:
        cursor = dict_cursor(conn)

        cursor.execute(
            """
            SELECT b.bookId, b.name, b.author, b.price, b.catId,
                   c.categoryname
            FROM book b
            JOIN category c ON b.catId = c.id
            ORDER BY b.name
            """
        )

        rows = cursor.fetchall()

        for row in rows:
            row["price"] = float(row["price"])

        return rows

    finally:
        conn.close()


def get_book_by_id(book_id):
    conn = get_connection()

    try:
        cursor = dict_cursor(conn)

        cursor.execute(
            """
            SELECT b.bookId, b.name, b.author, b.price, b.catId,
                   c.categoryname
            FROM book b
            JOIN category c ON b.catId = c.id
            WHERE b.bookId = %s
            """,
            (book_id,),
        )

        row = cursor.fetchone()

        if row:
            row["price"] = float(row["price"])

        return row

    finally:
        conn.close()


def create_book(name, author, price, cat_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO book (name, author, price, catId)
            VALUES (%s, %s, %s, %s)
            """,
            (name, author, price, cat_id),
        )

        conn.commit()

        return cursor.lastrowid

    finally:
        conn.close()


def update_book(book_id, name, author, price, cat_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE book
            SET name = %s,
                author = %s,
                price = %s,
                catId = %s
            WHERE bookId = %s
            """,
            (name, author, price, cat_id, book_id),
        )

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()


def delete_book(book_id):
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM book
            WHERE bookId = %s
            """,
            (book_id,),
        )

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()
    