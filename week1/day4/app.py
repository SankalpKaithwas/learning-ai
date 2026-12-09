from fastapi import FastAPI

app = FastAPI()
# app = FastAPI() creates the application object. Everything else attaches to it, similar to the application context in Spring.

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI"}
# @app.get("/") is a decorator, like @dataclass.
# It registers the function below it as the handler for GET requests to /, like @GetMapping("/").
# The function returns a plain dict, and FastAPI converts it to a JSON response for you.
# In Spring you'd return an object, and Jackson would do the conversion.

@app.get("/products/{product_id}")
def read_product(product_id: int, detailed: bool = False):
    return {"id": product_id, "detailed": detailed}
# "/products/{product_id}" has a path variable in braces.
# FastAPI passes it to the parameter with the same name, like @PathVariable.
# product_id: int is a type hint, and this time it's used. FastAPI runs the
# value through Pydantic, so "5" from the URL becomes the int 5, and "abc" is rejected before your function runs.
# detailed: bool = False doesn't appear in the path, so FastAPI treats it as a query parameter with a
# default value, like @RequestParam(defaultValue = "false").