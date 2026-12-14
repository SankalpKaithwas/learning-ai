## Week 1, Day 1 (venv, Git, Python basics)

- **Built:** venv + GitHub repo, then practice scripts on variables, lists, dicts, sets, loops, comprehensions, string handling, word counting, and file reading.
 Mixing text and numbers, Functions.
- **Broke:**
  - PyCharm couldn't find `python.exe` after I renamed the folder, because the run configuration still had the old path.
  - My vowel filter let every letter through because I wrapped the condition in extra `[]`.
- **Learned:**
  - After renaming a project folder, recreate the `.venv` and delete the old run configuration.
  - Any non-empty list is truthy, even `[False]`, so never put brackets around a condition. Non-empty lists e.g., [1], [0], [[]]
  - Python is stricter than Java: `list.remove()` and `dict["missing"]` raise errors, where Java quietly returns false or null.
  - Float in Python is Java's Double.
  - Type casting.
  - strip() and split() methods on text.
  - Creating and calling Functions
- **Next:** Day 2: classes, dataclasses, type hints,exceptions, context managers, JSON, requirements.txt, and pytest.

## Week 1, Day 2 (Classes, Dataclasses, Functions, Exceptions, Module, Packages, Context Manager, Tests, JSON, pip manager, requirements)

- **Built:** 
  - Classes, Constructors, practice on model object(Product) to assign and get assigned value, Context manger,
  - Used dataclass annotation for type hint, exception handling and throwing custom exceptions using raise with try - except - finally block, 
  - used JSON serialization to convert python objects to JSON format and retrieve certain values from that JSON, 
  - Write JSON to a file and read from the file, 
  - pytest basics, 
  - pip(dependency manager) commands to generate requirements.txt containing all the dependencies of the project. 

- **Broke:** 
  - When running the .py file from inside the file explorer menu using cmd or PowerShell, gives ModuleNotFoundError but not in PyCharm because Python puts the script's folder on the import path, not its parent.
  - When using dataclass, field declare with default values before non default fields gives - TypeError.
  - using set inside a dict to form a JSON objects gives TypeError.

- **Learned:** 
  - For ModuleNotFoundError - "Run entry points, not package internals". Files inside a package (models.py, pricing.py) are meant to be imported, not run. Run use_package.py, which sits next to the package.
    - use "python -m shop.models" from the folder that contains the package, when you want to run one module.
  - Always declare field with default values after non default field when using dataclasses.
  - `__name__` is a special variable. Python sets its value to "`__main__`" on program execution. When another file imports it, `__name__` becomes that module's name ("product_utils")
  - Every test should start with "test_" (e.g. test_test_name), otherwise it will be defined as a normal function.
  - requirements.txt file list all the dependency that pip (dependency manager) pinned in that file. All the dependency with exact version are present in requirements.txt file. But uninstalling httpx left its five dependencies behind.
  - `__init__.py` marks the folder as a package, and it runs when the package is first imported. `__init__.py` runs once per program run, the first time anything from the package is imported. `__init__.py` is the constructor just like java's constructor.
  - @dataclass sits above the class and is called a decorator. It writes boilerplate for you: `__init__`, a readable `__str__/__repr__`, and `__eq__`. It is like a java record.
   - JSON doesn't support set as a type. So convert set to list first - sorted(set) or list(set).
   - pytest.raises, is used to assert an exception just like java's assertThrows if the code inside raises that exception, and fails if it doesn't.

- **Next:** Day 3: Pydantic and HTTP clients,Pydantic models with validation (types, required fields, constraints, nested
models),Parse and validate JSON, Use httpx or requests to call a public API and validate the response with a Pydantic model.

## Week 1, Day 3: Pydantic and HTTP clients, Pydantic models with validation (types, required fields, constraints, nested models), Parse and validate JSON, Use httpx or requests to call a public API and validate the response with a Pydantic model.

- **Built:** 
   - Product class field validation using Pydantic
   - Defined a set of rules for Product field values.
   - Added custom exception to be thrown in case of field values are not as expected.
   - Used ConfigDict to make Field validation more specific and restrictive.
   - Build a nested model: for Product to have Category(nested model) as a type
   - Used httpx to call endpoint to receive and validate JSON against a model/Class/type.

- **Broke:** 
  - I ran The pip freeze | Out-File ... requirements.txt command in the day2 folder due to which the parent/root directory didn't have the requirements.txt file.

- **learned:**
  - Always run the "pip freeze | Out-File ... requirements.txt command" inside the project root folder
  - from pydantic import BaseModel is same as java class Product extends BaseModel while using Pydantic for validating fields.
  - pydantic gives all the errors togather, not just one.
  - Coercion: Coercion is automatic casting of data if the data is correct i.e. can be parsed. Ex: a value of type float "212.5" can be converted into a float but a value of "add" will get reject rejected. Also, Coercion checks the data value when the object is created, unlike the dataclass.
  - Pydantic applies constraints to model fields using the Field() function. The Field() function is the standard approach for defining constraints like range limits, string lengths, and regex patterns directly within a Pydantic BaseModel.
  - __main__ is the module(.py file) name. 
  - Nested models: How a model/class can be nested into another model/class.
  - How to define a JSON string using triple quotes ("""). JSON parsing using Pydantic's model_validate_json() and model_validate() method.
  - By default, unknown fields are ignored by Pydantic unless we use ConfigDict(extra="forbid" or "ignore" (the default) and "allow" (keep them as extra attributes)) inside the model. This way we can make our model strict for the types and number of attributes to be supported.
  - How to make a field optional by using None = None after the field declaration with 'Or' operator(|). And the difference between Nullable(None) and "can be None". 
  - If a field is not declared optional or having some default value then we will get "Field required" error.
  - A chart to summarize how to declare optional fields (Nullable versus optional)-
   
    |Declaration	|Must be provided?	|Can be None?|
    |---|---|---|
    |x: float|	yes|	no|
    |x: float `'Or operator'` None| 	yes |	yes|
    |x: float = 0|	no (default is 0)|	no|
    |x: float `'Or operator'` None = None	|   no (default is None)	|   yes|

  - httpx: To call an endpoint using httpx.get(url, timeout) method which returns a response object. that response object has status codes and the actual data being asked for. So this response can be parsed into a python object and then can be validated against a model using model_validate(response.json())
  - using different status check methods on response object we can validate data before any ValidationError occurs.(Tip:  Always check the status code first, then validate the body. )
  - When handling exceptions make sure child exceptions are declared before parent exception for the right exception to be caught. Unlike Java there are no errors show in IDE if the Parent exception sits above child exception. So order of catching exception matter if we want to catch right exceptions.

- **Next:** Day 4: FastAPI basics,Routes, path and query parameters, request bodies, response models, status codes, Uvicorn, automatic Swagger docs.
Build CRUD endpoints for a simple Product resource (in-memory storage)

## Week 1, Day 4: FastAPI basics, Routes, path and query parameters, request bodies, response models, status codes, Uvicorn, automatic Swagger docs. Build CRUD endpoints for a simple Product resource (in-memory storage)

- **Built:** -
  - Created a normal web app to display a message using FastAPI.
  - Created a Products Application mapping to CREATE, POST, UPDATE, DELETE API calls using Uvicorn server.
  - Used field_validator to validate Fields against null values.
  - Built custom exception handlers using HTTPException.
  
- **Broke:** 
  - When providing the price or any other field with a null value in request the null value doesn't get rejected and that specific field value updates to null(None), which is a wrong behavior as price cannot be null.

- **learned:**
  - Uvicorn: FastAPI is Python's framework for building REST APIs, and it's built on the Pydantic models using @app.get annotation/decorator on method to map endpoints.
  - Run the app using Uvicorn app_name(module):app --reload inside the app.py module. Use http://127.0.0.1:8000 to call different endpoints.
  - Use http://127.0.0.1:8000/docs to access FastAPI Swagger UI.(Automatically created by FastAPI using Type Hints and Pydantic Models as Spring-doc does from annotations) And raw schema can be accessed at http://127.0.0.1:8000/openapi.json.
  - FastAPI runs Pydantic to check the inputs in request and catches the error before any mapped(GET, POST... ) function is called.
  - field_validator runs first then Pydantic's validation i.e. field constraints run to check for valid inputs.
  - To call POST, PATCH, DELETE, GET endpoints using respective handlers.
  - By default, Pydantic doesn't run validators on default values. It only validates what the client actually sent, so omitting price(or any other field) skips the check.
  - Also. if no fields are present in the request i.e. a request is empty body {} then nothing will update because there is nothing to update(PATCH)[A design choice, we can make it return something - 400 or 422 ].
  - But in terms of POST request an empty body {} will get rejected because creating a product requires to have some field and there values.
  - "model_dump(exclude_unset=True)" excludes the field that doesn't have any value passed as a request. 
  - field with null values gives "422: Unprocessable Content" unlike spring which gives 400 Bad Request.
  - global next_id is needed because assigning to a module-level variable inside a function would otherwise create a new local variable. Without it, next_id += 1 fails. It's roughly like using a static field in Java, but you have to say so explicitly. 

- **Next:** Day 5: Async Python
Understand async/await, the event loop, and when async helps (I/O waiting, not CPU
work).
Use asyncio.gather and an async httpx client to make several calls concurrently.
Convert two of your FastAPI endpoints to async and measure the difference.

## Week 1, Day 5: Async Python.
- **Built:** 
   - coroutines using async( a single thread)
   - using asyncio for multiple request
   - using asyncio for concurrency

- **Broke:**
  - TypeError from using a list as a key because list is mutable and mutable's are not hashable.

- **learned:**
  - Async is still one thread. Tasks take turns, switching only at await points. That's why it helps when code is waiting (network, disk, a database) and does nothing for heavy calculation, which keeps the thread busy the whole time. 
  - This helps in concurrency.
  - Async is one thread and every Task take turns, switching only at await points.
  - "async helps with I/O waiting, not CPU work" - While one request waits for the network or database, the event loop uses that time to run other tasks.
  - `async/await` and asyncio.gather()
  - Use async def when the body awaits async libraries (httpx.AsyncClient, async database drivers). Use plain def when it calls blocking code (requests, a regular database driver, heavy file work). And never put blocking calls inside async def.
  - In java we use CompletableFuture.allOf(...) fo asynchronization.
  - how hashing works and why mutable keys are not hashable.

 - **Next:** 
Day 6: Mini project
Rebuild a slimmed-down version of your Spring Boot product API in FastAPI with SQLite.
Add input validation, error handling, and at least 10 pytest tests.
Write a README and push to GitHub.