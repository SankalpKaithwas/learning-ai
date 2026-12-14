from decimal import Decimal
from sqlalchemy import Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from database import engine
# from database import engine reuses the engine of database.py

class Base(DeclarativeBase):
    pass
# Base is the parent class that keeps track of all your tables. pass means it adds nothing of its own.

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))

# class Product(Base) is your @Entity, and __tablename__ is your @Table(name=...).
# Decimal is Python's BigDecimal, the right type for money.
# Mapped[int] declares the Python type, and mapped_column(...) configures the column.
# primary_key=True is @Id. SQLite generates the integer for you.
# Mapped[str] without "| None" makes the column NOT NULL.


Base.metadata.create_all(engine)

# create_all creates the tables that are missing, similar to a basic ddl-auto.
"""
# IMP: create_all creates missing tables but never alters existing ones. So we need to delete
  the products.db file first if we want to update the table.
"""