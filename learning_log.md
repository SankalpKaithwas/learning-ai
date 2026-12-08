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
  - used json serialization to convert python objects to JSON format and retrieve certain values from that json, 
  - Write json to a file and read from the file, 
  - pytest basics, 
  - pip(dependency manager) commands to generate requirements.txt containing all the dependencies of the project. 

- **Broke:** 
  - When running the .py file from inside the file explorer menu using cmd or powershell, gives ModuleNotFoundError but not in pycharm because Python puts the script's folder on the import path, not its parent.
  - When using dataclass, field declare with default values before non default fields gives - TypeError.
  - using set inside a dict to form a json objects gives TypeError.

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
   - pytest.raises, is used to assert a exception just like java's assertThrows if the code inside raises that exception, and fails if it doesn't.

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

- **learn:**
  - Always run the "pip freeze | Out-File ... requirements.txt command" inside the project root folder
  - from pydantic import BaseModel is same as java class Product extends BaseModel while using Pydantic for validating fields.
  - pydantic gives all the errors togather, not just one.
  - Coercion: Coercion is automatic casting of data if the data is correct i.e. can be parsed. Ex: a value of type float "212.5" can be converted into a float but a value of "add" will get reject rejected. Also, Coercion checks the data value when the object is created, unlike the dataclass.
  - Pydantic applies constraints to model fields using the Field() function. The Field() function is the standard approach for defining constraints like range limits, string lengths, and regex patterns directly within a Pydantic BaseModel.
  - __main__ is the module(.py file) name. 
  - Nested models: How a model/class can be nested into another model/class.
  - How to define a json string using triple quotes ("""). Json parsing using Pydantics model_validate_json() and model_validate() method.
  - By default unknown fields are ignored by Pydantic unless we use ConfigDict(extra="forbid" or "ignore" (the default) and "allow" (keep them as extra attributes)) inside the model. This way we can make our model strict for the types and number of attributes to be supported.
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

- **Next:** Day 4: FastAPI basics,Routes, path and query parameters, request bodies, response models, status codes, uvicorn, automatic Swagger docs.
Build CRUD endpoints for a simple Product resource (in-memory storage)