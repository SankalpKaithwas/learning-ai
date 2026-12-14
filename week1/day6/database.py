from pathlib import Path
from sqlalchemy import create_engine, text

DB_PATH = Path(__file__).parent / "products.db"
engine = create_engine(f"sqlite:///{DB_PATH}", echo=True)

if __name__ == "__main__":
    with engine.connect() as conn:
        version = conn.execute(text("SELECT sqlite_version()")).scalar()
        print("SQLite version:", version)

# DB_PATH puts the database file next to this script, wherever you run it from.
# create_engine sets up access to the database, much like a DataSource in Java. It doesn't connect yet.
# "sqlite:///" is the connection URL, like a JDBC URL.
# "echo=True" logs the SQL, like spring.jpa.show-sql=true.(SQL logging)
# "with engine.connect()" opens a connection and releases it automatically, like try-with-resources.
# "text(...)" marks a string as raw SQL.
# ".scalar()" returns the first column of the first row.
# the version check is inside a main guard, so that importing the file doesn't run it
