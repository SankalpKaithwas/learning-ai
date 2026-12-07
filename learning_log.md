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
