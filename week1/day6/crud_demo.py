from decimal import Decimal
from sqlalchemy import select
from sqlalchemy.orm import Session
from database import engine
from models import Product

with Session(engine) as session:
    product = Product(name="Laptop", price=Decimal("999.99"))
    session.add(product)
    session.commit()
    print("Saved id:", product.id)

with Session(engine) as session:
    for p in session.scalars(select(Product)):
        print(p.id, p.name, p.price)

# Session is like JPA's EntityManager: it tracks your objects and runs the transaction.
# Decimal("999.99") is built from a string to keep the value exact, as with new BigDecimal("999.99").
# session.add marks the object to be saved, like persist. No INSERT has run yet.
# session.commit() sends the INSERT and commits it. commit() does two things. It first
# flushes (sends the INSERT), then commits the transaction.
# product.id is filled in by the database. After a commit, SQLAlchemy reloads the
# object, so you'll see a SELECT in the log.
# select(Product) builds a query, similar to JPQL select p from Product p.
# session.scalars(...) returns Product objects rather than raw rows.