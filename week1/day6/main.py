from typing import Annotated
from fastapi import Depends, FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session
from database import engine
from models import Product
from schemas import ProductCreate, ProductOut

app = FastAPI()


def get_session():
    with Session(engine) as session:
        yield session

# "get_session()" opens one session per request. yield hands it over, and it closes afterwards.

SessionDep = Annotated[Session, Depends(get_session)]
# "Depends" is FastAPI's dependency injection, similar to @Autowired.
# Annotated attaches extra information to a type:
# (SessionDep = Annotated[Session, Depends(get_session)]). This means "the type
# is Session, and FastAPI should get it from get_session". Python itself ignores the
# second part, but FastAPI reads it. In Java terms it's like @Autowired Session session,
# and SessionDep is a short name so you don't repeat it.

@app.post("/products", response_model=ProductOut, status_code=201)
def create_product(data: ProductCreate, session: SessionDep):
    product = Product(**data.model_dump())
    session.add(product)
    session.commit()
    return product

# Product(**data.model_dump()) turns the DTO into an entity.

@app.get("/products", response_model=list[ProductOut])
def list_products(session: SessionDep):
    return session.scalars(select(Product)).all()

"""
The endpoints use plain def because this database code is blocking.
"""

# .get will give output as -
"""
{
"name": "Mouse",
"price": "19.49",
"id": 2
}
"""
# Price as a string is deliberate. JSON has no Decimal type, and many clients
# read JSON numbers as floating point, which can lose precision.
# So Pydantic sends Decimal as a string. It's still a Decimal inside your code.
# Jackson differs: it writes BigDecimal as a number by default.