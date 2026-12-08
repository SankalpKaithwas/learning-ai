import httpx
from pydantic import BaseModel


class Todo(BaseModel):
    userId: int
    id: int
    title: str
    completed: bool


response = httpx.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)
response.raise_for_status()
print(response.status_code)
print(response.headers["content-type"])

data = response.json()
print(f"type of data - {type(data)}")
print(data)

todo = Todo.model_validate(data)
print(todo)
print(todo.title)

"""
# httpx.get(url, timeout=10) sends an HTTP GET request and returns a response object. 
  It's a blocking call. timeout=10 makes it give up after 10 seconds instead of hanging, 
  which matters for any real service.
# response.headers["content-type"] reads a response header. Headers behave like a dict, 
  and the keys are case-insensitive.
# response.json() parses the body into Python objects. It's the same 
  as json.loads(response.text), and here it returns a dict.
# Todo.model_validate(data) hands that dict to Pydantic.
  If the API's response has the wrong shape, yan error will be thrown.  
# raise_for_status() accepts any 2xx (200, 201, 204). If your test 
needs exactly 201 Created, you compare response.status_code == 201 yourself. 
"""
