from pydantic import BaseModel, ValidationError
import httpx

BASE_URL = "https://jsonplaceholder.typicode.com"

""" Python has no final, so ALL_CAPS is the convention for "don't change this"."""

class Todo(BaseModel):
    userId: int
    id: int
    title: str
    completed: bool


def fetch_todo(todo_id: int) -> Todo | None:
    try:
        response = httpx.get(f"{BASE_URL}/todos/{todo_id}", timeout=0.001)
        response.raise_for_status()
        return Todo.model_validate(response.json())
    except httpx.HTTPStatusError as error:
        print(f"Bad status: {error.response.status_code}")
        print(f"Bad status: {error.response}")
    except httpx.RequestError as error:
        print(f"Network problem: {error}")
    except httpx.TimeoutException:
        print("Request Time Out")
    except ValidationError as error:
        print(f"Unexpected Response shape: {error.error_count()} problems")
    return None

# Explanation -
# Todo | None on fetch_todo says it returns either a Todo or None
# error.response.status_code reads the status code from the exception itself, because
# HTTPStatusError carries the response that caused it.
# timeout is a kind of RequestError.



def fetch_user_todo(user_id: int) -> list[Todo]:
    response = httpx.get(f"{BASE_URL}/todos",params={"userId": user_id}, timeout=10)
    response.raise_for_status()
    return [Todo.model_validate(item) for item in response.json()]

# params={"userId": user_id} adds a query string, producing /todos?userId=1.
# [Todo.model_validate(item) for item in response.json()] is a list comprehension over the
#  response, which here is a list of dicts. Each one becomes a validated Todo.

print(fetch_todo(1))
print(fetch_todo(99999))

todos= fetch_user_todo(1)
print(len(todos))

done = [todo.title for todo in todos if todo.completed]
print(len(done))
# done is a second comprehension with a filter. It keeps only the titles of completed todos.