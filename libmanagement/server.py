import json
import mimetypes
import os
import re

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

import db

from config import SERVER_PORT


# Find the location of the current project folder.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# Create the path to the static folder.
# The static folder will contain:
# index.html, style.css, and script.js
STATIC_DIR = os.path.join(BASE_DIR, "static")


# This function sends JSON responses
# from the Python backend to the frontend.
def json_response(handler, status, data):

    body = json.dumps(
        data,
        default=str
    ).encode("utf-8")

    handler.send_response(status)

    handler.send_header(
        "Content-Type",
        "application/json"
    )

    handler.send_header(
        "Content-Length",
        str(len(body))
    )

    handler.send_header(
        "Access-Control-Allow-Origin",
        "*"
    )

    handler.end_headers()

    handler.wfile.write(body)


# This function reads JSON data
# sent by the frontend.
def read_json_body(handler):

    length = int(
        handler.headers.get(
            "Content-Length",
            0
        )
    )

    if length == 0:
        return {}

    raw = handler.rfile.read(length)

    return json.loads(
        raw.decode("utf-8")
    )


# This class creates the backend
# for the Library Management System.
class LibraryHandler(BaseHTTPRequestHandler):


    # Displays server activity in the terminal.
    def log_message(self, format, *args):

        print(
            f"[{self.log_date_time_string()}] "
            f"{format % args}"
        )


    # Allows the frontend to send
    # GET, POST, PUT, and DELETE requests.
    def do_OPTIONS(self):

        self.send_response(204)

        self.send_header(
            "Access-Control-Allow-Origin",
            "*"
        )

        self.send_header(
            "Access-Control-Allow-Methods",
            "GET, POST, PUT, DELETE, OPTIONS"
        )

        self.send_header(
            "Access-Control-Allow-Headers",
            "Content-Type"
        )

        self.end_headers()


    # -------------------------
    # GET REQUESTS
    # -------------------------

    def do_GET(self):

        parsed = urlparse(self.path)

        path = parsed.path


        # Get all categories.
        if path == "/api/categories":

            try:

                data = db.get_all_categories()

                json_response(
                    self,
                    200,
                    {
                        "success": True,
                        "data": data
                    }
                )

            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        # Get all books.
        if path == "/api/books":

            try:

                data = db.get_all_books()

                json_response(
                    self,
                    200,
                    {
                        "success": True,
                        "data": data
                    }
                )

            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        # Get one book using its ID.
        match = re.match(
            r"^/api/books/(\d+)$",
            path
        )

        if match:

            try:

                book_id = int(
                    match.group(1)
                )

                book = db.get_book_by_id(
                    book_id
                )

                if book:

                    json_response(
                        self,
                        200,
                        {
                            "success": True,
                            "data": book
                        }
                    )

                else:

                    json_response(
                        self,
                        404,
                        {
                            "success": False,
                            "error": "Book not found"
                        }
                    )

            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        # If the request is not for an API,
        # display the frontend files.
        self.serve_static(path)


    # -------------------------
    # POST REQUESTS
    # -------------------------

    def do_POST(self):

        parsed = urlparse(self.path)

        path = parsed.path


        # Read the JSON sent by JavaScript.
        try:

            body = read_json_body(self)

        except json.JSONDecodeError:

            json_response(
                self,
                400,
                {
                    "success": False,
                    "error": "Invalid JSON"
                }
            )

            return


        # Add a new category.
        if path == "/api/categories":

            name = body.get(
                "categoryname",
                ""
            ).strip()


            if not name:

                json_response(
                    self,
                    400,
                    {
                        "success": False,
                        "error":
                        "Category name is required"
                    }
                )

                return


            try:

                new_id = db.create_category(
                    name
                )

                json_response(
                    self,
                    201,
                    {
                        "success": True,

                        "data": {
                            "id": new_id,
                            "categoryname": name
                        }
                    }
                )

            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        # Add a new book.
        if path == "/api/books":

            name = body.get(
                "name",
                ""
            ).strip()

            author = body.get(
                "author",
                ""
            ).strip()

            price = body.get(
                "price"
            )

            cat_id = body.get(
                "catId"
            )


            if (
                not name
                or not author
                or price is None
                or not cat_id
            ):

                json_response(
                    self,
                    400,
                    {
                        "success": False,
                        "error":
                        "All book fields are required"
                    }
                )

                return


            try:

                new_id = db.create_book(
                    name,
                    author,
                    float(price),
                    int(cat_id)
                )

                book = db.get_book_by_id(
                    new_id
                )

                json_response(
                    self,
                    201,
                    {
                        "success": True,
                        "data": book
                    }
                )

            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        json_response(
            self,
            404,
            {
                "success": False,
                "error": "Not found"
            }
        )


    # -------------------------
    # PUT REQUESTS
    # -------------------------

    def do_PUT(self):

        parsed = urlparse(self.path)

        path = parsed.path


        try:

            body = read_json_body(self)

        except json.JSONDecodeError:

            json_response(
                self,
                400,
                {
                    "success": False,
                    "error": "Invalid JSON"
                }
            )

            return


        # Update a category.
        match_category = re.match(
            r"^/api/categories/(\d+)$",
            path
        )


        if match_category:

            category_id = int(
                match_category.group(1)
            )

            name = body.get(
                "categoryname",
                ""
            ).strip()


            if not name:

                json_response(
                    self,
                    400,
                    {
                        "success": False,
                        "error":
                        "Category name is required"
                    }
                )

                return


            try:

                updated = db.update_category(
                    category_id,
                    name
                )


                if updated:

                    json_response(
                        self,
                        200,
                        {
                            "success": True,

                            "data": {
                                "id": category_id,
                                "categoryname": name
                            }
                        }
                    )

                else:

                    json_response(
                        self,
                        404,
                        {
                            "success": False,
                            "error":
                            "Category not found"
                        }
                    )


            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        # Update a book.
        match_book = re.match(
            r"^/api/books/(\d+)$",
            path
        )


        if match_book:

            book_id = int(
                match_book.group(1)
            )

            name = body.get(
                "name",
                ""
            ).strip()

            author = body.get(
                "author",
                ""
            ).strip()

            price = body.get(
                "price"
            )

            cat_id = body.get(
                "catId"
            )


            if (
                not name
                or not author
                or price is None
                or not cat_id
            ):

                json_response(
                    self,
                    400,
                    {
                        "success": False,
                        "error":
                        "All book fields are required"
                    }
                )

                return


            try:

                updated = db.update_book(
                    book_id,
                    name,
                    author,
                    float(price),
                    int(cat_id)
                )


                if updated:

                    book = db.get_book_by_id(
                        book_id
                    )

                    json_response(
                        self,
                        200,
                        {
                            "success": True,
                            "data": book
                        }
                    )

                else:

                    json_response(
                        self,
                        404,
                        {
                            "success": False,
                            "error":
                            "Book not found"
                        }
                    )


            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        json_response(
            self,
            404,
            {
                "success": False,
                "error": "Not found"
            }
        )


    # -------------------------
    # DELETE REQUESTS
    # -------------------------

    def do_DELETE(self):

        parsed = urlparse(self.path)

        path = parsed.path


        # Delete a category.
        match_category = re.match(
            r"^/api/categories/(\d+)$",
            path
        )


        if match_category:

            try:

                category_id = int(
                    match_category.group(1)
                )

                deleted = db.delete_category(
                    category_id
                )


                if deleted:

                    json_response(
                        self,
                        200,
                        {
                            "success": True,
                            "message":
                            "Category deleted"
                        }
                    )

                else:

                    json_response(
                        self,
                        404,
                        {
                            "success": False,
                            "error":
                            "Category not found"
                        }
                    )


            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        # Delete a book.
        match_book = re.match(
            r"^/api/books/(\d+)$",
            path
        )


        if match_book:

            try:

                book_id = int(
                    match_book.group(1)
                )

                deleted = db.delete_book(
                    book_id
                )


                if deleted:

                    json_response(
                        self,
                        200,
                        {
                            "success": True,
                            "message":
                            "Book deleted"
                        }
                    )

                else:

                    json_response(
                        self,
                        404,
                        {
                            "success": False,
                            "error":
                            "Book not found"
                        }
                    )


            except Exception as error:

                json_response(
                    self,
                    500,
                    {
                        "success": False,
                        "error": str(error)
                    }
                )

            return


        json_response(
            self,
            404,
            {
                "success": False,
                "error": "Not found"
            }
        )


    # -------------------------
    # FRONTEND FILES
    # -------------------------

    def serve_static(self, path):

        # Open index.html when the user
        # visits the main website address.
        if path == "/":

            path = "/index.html"


        file_path = os.path.normpath(

            os.path.join(

                STATIC_DIR,

                path.lstrip("/")
            )
        )


        # Show a 404 error if
        # the requested file does not exist.
        if (
            not file_path.startswith(
                STATIC_DIR
            )

            or not os.path.isfile(
                file_path
            )
        ):

            self.send_error(
                404,
                "File not found"
            )

            return


        # Find the file type.
        mime, _ = mimetypes.guess_type(
            file_path
        )

        mime = (
            mime
            or "application/octet-stream"
        )


        # Read the requested frontend file.
        with open(
            file_path,
            "rb"
        ) as file:

            content = file.read()


        # Send the frontend file
        # to the browser.
        self.send_response(200)

        self.send_header(
            "Content-Type",
            mime
        )

        self.send_header(
            "Content-Length",
            str(len(content))
        )

        self.end_headers()

        self.wfile.write(content)


# Starts the Python web server.
def run_server():

    server = HTTPServer(

        (
            "localhost",
            SERVER_PORT
        ),

        LibraryHandler
    )


    print(
        f"Library Management System running at "
        f"http://localhost:{SERVER_PORT}"
    )

    print(
        "Press Ctrl+C to stop"
    )


    try:

        server.serve_forever()


    except KeyboardInterrupt:

        print(
            "\nServer stopped."
        )

        server.server_close()


# Run the server when
# server.py is executed directly.
if __name__ == "__main__":

    run_server()