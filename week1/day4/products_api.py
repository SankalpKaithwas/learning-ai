from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI()


class ProductIn(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    price: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)


# ProductIn is the request model: what a client sends.
# It has no id, because the server assigns it.
# Java comparison: a request DTO.
# Order - Parents field comes first in order then any other fields in response.

class Product(ProductIn):
    id: int


# class Product(ProductIn): id: int inherits the three fields and adds id.
# That's the response model, like class Product extends ProductIn.
# Pydantic models inherit like normal classes.

products: dict[int, Product] = {}
next_id = 1


# products: dict[int, Product] = {} is the in-memory storage, a dict from id to product.
# It lives in the running process, so it's lost when the server restarts.
# The : dict[int, Product] hint says what's inside.
# next_id = 1 is a counter for new ids.
# the data lives in a Python dict inside the running process, so any restart wipes it.
# It's roughly like using a static field in Java, but you have to say so explicitly.

@app.post("/products", response_model=Product, status_code=201)
def create_product(product: ProductIn):
    global next_id
    new_product = Product(id=next_id, **product.model_dump())
    products[next_id] = new_product
    next_id += 1
    return new_product


# @app.post("/products", response_model=Product, status_code=201) registers a POST handler.
# status_code=201 sets the Created status instead of the default 200.
# response_model=Product makes FastAPI validate and shape the response with that model, like returning a DTO.
# product: ProductIn is a parameter whose type is a Pydantic model, so FastAPI reads the JSON request
# body, validates it, and passes a ProductIn object. It's @RequestBody @Valid in Spring.
# global next_id is needed because assigning to a module-level variable inside a function would
# otherwise create a new local variable. Without it, next_id += 1 fails.
# Product(id=next_id, **product.model_dump()) builds the response object.
# model_dump() gives a dict like {"name": "Laptop", "price": 999.99, "stock": 0}, and ** unpacks
# it into keyword arguments, so this is the same as Product(id=1, name="Laptop", price=999.99, stock=0).


@app.get("/products", response_model=list[Product])
def list_products():
    return list(products.values())


# list(products.values()) turns the dict's values into a list for the list endpoint.

@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    return products[product_id]


# raise HTTPException(status_code=404, detail="Product not found") stops the handler and returns
# an error response, like ResponseStatusException in Spring. The detail text goes in the JSON body.

# PATCH Request-

class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=50)
    price: float | None = Field(default=None, gt=0)
    stock: int | None = Field(default=0, ge=0)

    @field_validator("name", "price", "stock", mode="before")
    @classmethod
    def no_explicit_null(cls, value):
        if value is None:
            raise ValueError("This field cannot be null, leave it out instead")
        return value

# ProductUpdate is a third model, the request model for a partial update. Every field is type | None = None, so
# the client can leave any of them out. The constraints still apply to whatever is sent.
# @field_validator("name", "price", "stock", mode="before") registers one check for all three fields.
# mode="before" means it runs on the raw input, before Pydantic's own type checks.
# @classmethod makes it a method that receives the class (cls) instead of an object (self).
# Pydantic requires this form for validators. It's like a static method in Java.
# def no_explicit_null(cls, value): receives each field's incoming value.
# if value is None: raise ValueError(...) rejects an explicit null.
# Pydantic turns this ValueError into a validation error, and FastAPI shows it as a 422.
# return value passes the value on, unchanged. A validator must return the value, or the field becomes None.
# By default, Pydantic doesn't run validators on default values. It only validates what the client
# actually sent, so omitting price skips the check.


@app.patch("/products/{product_id}", response_model=Product)
def update_product(product_id: int, update: ProductUpdate):
    if product_id not in products:
        raise HTTPException(status_code=404, detail=f"Product Not Found with Id: {product_id}")
    changes_to_be_made = update.model_dump(exclude_unset=True)
    updated_product = products[product_id].model_copy(update=changes_to_be_made)
    products[product_id] = updated_product
    return updated_product


# update: ProductUpdate makes FastAPI read the JSON body into this model, like @RequestBody in Spring.
# update.model_dump(exclude_unset=True) builds a dict containing only the fields the client
# actually sent. If the body is {"stock": 5}, changes_to_be_made is {"stock": 5}
# ** Without exclude_unset, you'd get all three keys with None for the ones left out, which would overwrite real values.
# products[product_id].model_copy(update=changes_to_be_made) creates a copy of the stored product with
# those changes applied,The original isn't modified.
# products[product_id] = updated_product stores the copy, and 'return updated_product' sends it
# back, shaped by response_model=Product.

# DELETE Request -
@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail=f"Product Not Found with Id: {product_id}")
    del products[product_id]

# @app.delete(..., status_code=204) registers a DELETE handler.
# 204 No Content means "Success, nothing to send back", so the function returns nothing.
# del products[product_id] removes the key from the dict. It's map.remove(id) in Java.
