# Mini project: Product's API: REST API with FastAPI,SQLAlchemy, SQLite and Pydantic.

- **Info:**
  Products API using FastAPI to map to GET, POST, PATCH and DELETE endpoints, SQLAlchemy 2.x an
  ORM tool for database integration using SQLite, Pydantic for
  validations and
  pytest for writing tests cases, Similar to Spring Boot Products API using Spring Data JPA and hibernate for
  Persistence (SQLAlchemy), MySQL/h2 (SQLite) database With OpenAPI/Swagger.

## 🧰 Tech Stack

| Layer         | Technology |
|---------------|------------|
| Persistence   | SQLAlchemy |
| Database      | SQLite     |
| Testing       | pytest     |
| Validation    | Pydantic   |
| Web Framework | FastAPI    |

- **Setup and run:**
    - Create a virtual environment using below command in your project root directory:
      `"python -m venv .venv"`
    - Then activate it by running the command,
      PowerShell: `.venv\Scripts\Activate.ps1`
      OR
      cmd: `.venv\Scripts\activate.bat`
      Activation makes python and pip point to the venv's copies. Your terminal prompt should now start with (.venv).
    - Then run command:
      `"pip --version"`
      It should show a path inside your .venv folder.
    - To install every listed package/dependency at the specified versions,
      Run: `"pip install -r requirements.txt"` in the terminal.
    - Navigate to `week1/day6`: use command `cd week1/day6`
    - To `start the app`, use command inside directory(week1/day6) containing main.py:
      `uvicorn main:app --reload`
    - Open [Swagger UI](http://127.0.0.1:8000/docs) to access FastAPI swagger UI to make endpoint calls.
    - To `Run Tests` use : `pytest -v` OR to run specific tests cases use:
      `pytest -v -k Keyword`. Keyword is the name that a test name contains. Make sure you are in the right directory
      inside the project while running the tests.

## 📡 API Endpoints

| Endpoint               | Type   | Description                                         | Status Code(Success) | Status Code(Failure) |
|------------------------|--------|-----------------------------------------------------|----------------------|----------------------|
| /products              | POST   | Create a product                                    | 201                  | 409, 422             |
| /products              | GET    | Fetch all products                                  | 200                  |                      |
| /products/{product_id} | GET    | Fetch a product by id                               | 200                  | 404, 422             |
| /products/{product_id} | PATCH  | Partial update — send only `name`, `price`, or both | 200                  | 404, 409,422         |
| /products/{product_id} | DELETE | Delete a product by id                              | 204                  | 404, 422             |

- **Design notes:**
    - The App uses create_all for data definition. If making any changes to the schema, make sure to delete the
      products.db file and restart the Application. Later on Alembic can be used for database migration to help in this
      process.
    - Lower and Upper case names having `"Same"/"same"` name will be treated as duplicates in the application.
    - Tests uses in-memory database so that the real data(products.db file) is not affected by tests.