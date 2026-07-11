// Store the API addresses.

const categoryApi = "/api/categories";

const bookApi = "/api/books";


// Get the category HTML elements.

const categoryForm =
    document.getElementById("categoryForm");

const categoryId =
    document.getElementById("categoryId");

const categoryName =
    document.getElementById("categoryName");

const categorySubmitButton =
    document.getElementById("categorySubmitButton");

const cancelCategoryButton =
    document.getElementById("cancelCategoryButton");

const categoryList =
    document.getElementById("categoryList");


// Get the book HTML elements.

const bookForm =
    document.getElementById("bookForm");

const bookId =
    document.getElementById("bookId");

const bookName =
    document.getElementById("bookName");

const author =
    document.getElementById("author");

const price =
    document.getElementById("price");

const bookCategory =
    document.getElementById("bookCategory");

const bookSubmitButton =
    document.getElementById("bookSubmitButton");

const cancelBookButton =
    document.getElementById("cancelBookButton");

const bookTableBody =
    document.getElementById("bookTableBody");


// Store categories and books.

let categories = [];

let books = [];


// --------------------------------
// LOAD ALL DATA
// --------------------------------

async function loadData() {

    await loadCategories();

    await loadBooks();
}


// --------------------------------
// CATEGORY FUNCTIONS
// --------------------------------


// Get all categories from the backend.

async function loadCategories() {

    try {

        const response = await fetch(categoryApi);

        const result = await response.json();


        if (!result.success) {

            alert(result.error);

            return;
        }


        categories = result.data;


        displayCategories();

        displayCategoryOptions();


    } catch (error) {

        alert(
            "Unable to load categories: "
            + error.message
        );
    }
}


// Display categories on the webpage.

function displayCategories() {

    categoryList.innerHTML = "";


    if (categories.length === 0) {

        categoryList.innerHTML =
            "<p>No categories available.</p>";

        return;
    }


    categories.forEach(function (category) {

        const categoryItem =
            document.createElement("div");


        categoryItem.className =
            "category-item";


        categoryItem.innerHTML = `

            <span>
                ${category.categoryname}
            </span>

            <button
                type="button"
                onclick="editCategory(
                    ${category.id}
                )"
            >
                Edit
            </button>

            <button
                type="button"
                onclick="deleteCategory(
                    ${category.id}
                )"
            >
                Delete
            </button>

        `;


        categoryList.appendChild(
            categoryItem
        );
    });
}


// Add categories to the book form dropdown.

function displayCategoryOptions() {

    bookCategory.innerHTML = `

        <option value="">

            Select a category

        </option>

    `;


    categories.forEach(function (category) {

        const option =
            document.createElement("option");


        option.value =
            category.id;


        option.textContent =
            category.categoryname;


        bookCategory.appendChild(
            option
        );
    });
}


// Add or update a category.

categoryForm.addEventListener(

    "submit",

    async function (event) {


        // Prevent the webpage from refreshing.

        event.preventDefault();


        const name =
            categoryName.value.trim();


        if (!name) {

            alert(
                "Enter a category name."
            );

            return;
        }


        const editing =
            categoryId.value !== "";


        const url = editing

            ? `${categoryApi}/${categoryId.value}`

            : categoryApi;


        const method = editing

            ? "PUT"

            : "POST";


        try {

            const response = await fetch(

                url,

                {

                    method: method,

                    headers: {

                        "Content-Type":
                            "application/json"

                    },

                    body: JSON.stringify({

                        categoryname: name

                    })

                }

            );


            const result =
                await response.json();


            if (!result.success) {

                alert(result.error);

                return;
            }


            resetCategoryForm();


            await loadCategories();

            await loadBooks();


        } catch (error) {

            alert(
                "Unable to save category: "
                + error.message
            );
        }
    }
);


// Prepare a category for editing.

function editCategory(id) {

    const category =
        categories.find(

            function (item) {

                return item.id === id;

            }

        );


    if (!category) {

        return;
    }


    categoryId.value =
        category.id;


    categoryName.value =
        category.categoryname;


    categorySubmitButton.textContent =
        "Update Category";


    cancelCategoryButton.hidden =
        false;
}


// Delete a category.

async function deleteCategory(id) {

    const confirmed = confirm(

        "Are you sure you want to delete this category?"

    );


    if (!confirmed) {

        return;
    }


    try {

        const response = await fetch(

            `${categoryApi}/${id}`,

            {

                method: "DELETE"

            }

        );


        const result =
            await response.json();


        if (!result.success) {

            alert(result.error);

            return;
        }


        await loadCategories();


    } catch (error) {

        alert(
            "Unable to delete category: "
            + error.message
        );
    }
}


// Reset the category form.

function resetCategoryForm() {

    categoryForm.reset();


    categoryId.value = "";


    categorySubmitButton.textContent =
        "Add Category";


    cancelCategoryButton.hidden =
        true;
}


// Cancel category editing.

cancelCategoryButton.addEventListener(

    "click",

    resetCategoryForm

);


// --------------------------------
// BOOK FUNCTIONS
// --------------------------------


// Get all books from the backend.

async function loadBooks() {

    try {

        const response =
            await fetch(bookApi);


        const result =
            await response.json();


        if (!result.success) {

            alert(result.error);

            return;
        }


        books = result.data;


        displayBooks();


    } catch (error) {

        alert(
            "Unable to load books: "
            + error.message
        );
    }
}


// Display all books in the table.

function displayBooks() {

    bookTableBody.innerHTML = "";


    if (books.length === 0) {

        bookTableBody.innerHTML = `

            <tr>

                <td colspan="5">

                    No books available.

                </td>

            </tr>

        `;


        return;
    }


    books.forEach(function (book) {

        const row =
            document.createElement("tr");


        row.innerHTML = `

            <td>
                ${book.name}
            </td>

            <td>
                ${book.author}
            </td>

            <td>
                ₹${Number(
                    book.price
                ).toFixed(2)}
            </td>

            <td>
                ${book.categoryname}
            </td>

            <td>

                <button
                    type="button"
                    onclick="editBook(
                        ${book.bookId}
                    )"
                >
                    Edit
                </button>

                <button
                    type="button"
                    onclick="deleteBook(
                        ${book.bookId}
                    )"
                >
                    Delete
                </button>

            </td>

        `;


        bookTableBody.appendChild(
            row
        );
    });
}


// Add or update a book.

bookForm.addEventListener(

    "submit",

    async function (event) {


        // Prevent the webpage from refreshing.

        event.preventDefault();


        const data = {

            name:
                bookName.value.trim(),

            author:
                author.value.trim(),

            price:
                Number(price.value),

            catId:
                Number(
                    bookCategory.value
                )

        };


        if (

            !data.name

            || !data.author

            || price.value === ""

            || !data.catId

        ) {

            alert(
                "Enter all book details."
            );

            return;
        }


        const editing =
            bookId.value !== "";


        const url = editing

            ? `${bookApi}/${bookId.value}`

            : bookApi;


        const method = editing

            ? "PUT"

            : "POST";


        try {

            const response = await fetch(

                url,

                {

                    method: method,

                    headers: {

                        "Content-Type":
                            "application/json"

                    },

                    body:
                        JSON.stringify(data)

                }

            );


            const result =
                await response.json();


            if (!result.success) {

                alert(result.error);

                return;
            }


            resetBookForm();


            await loadBooks();


        } catch (error) {

            alert(
                "Unable to save book: "
                + error.message
            );
        }
    }
);


// Prepare a book for editing.

function editBook(id) {

    const book =
        books.find(

            function (item) {

                return item.bookId === id;

            }

        );


    if (!book) {

        return;
    }


    bookId.value =
        book.bookId;


    bookName.value =
        book.name;


    author.value =
        book.author;


    price.value =
        book.price;


    bookCategory.value =
        book.catId;


    bookSubmitButton.textContent =
        "Update Book";


    cancelBookButton.hidden =
        false;
}


// Delete a book.

async function deleteBook(id) {

    const confirmed = confirm(

        "Are you sure you want to delete this book?"

    );


    if (!confirmed) {

        return;
    }


    try {

        const response = await fetch(

            `${bookApi}/${id}`,

            {

                method: "DELETE"

            }

        );


        const result =
            await response.json();


        if (!result.success) {

            alert(result.error);

            return;
        }


        await loadBooks();


    } catch (error) {

        alert(
            "Unable to delete book: "
            + error.message
        );
    }
}


// Reset the book form.

function resetBookForm() {

    bookForm.reset();


    bookId.value = "";


    bookSubmitButton.textContent =
        "Add Book";


    cancelBookButton.hidden =
        true;
}


// Cancel book editing.

cancelBookButton.addEventListener(

    "click",

    resetBookForm

);


// --------------------------------
// START THE APPLICATION
// --------------------------------


// Load categories and books
// when the webpage opens.

loadData();