# ----------------------------
# SQLAlchemy imports
# ----------------------------

# create_engine → connects Python to the database
# Column → defines a column in a table
from sqlalchemy import create_engine

# sessionmaker → creates a "session" (a conversation with the database)
# declarative_base → base class used to define ORM models (tables as classes)
from sqlalchemy.orm import sessionmaker, declarative_base


# ----------------------------
# DATABASE CONNECTION
# ----------------------------

# This is the location of your SQLite database file
# "./test.db" means: create a file called test.db in the current folder
DATABASE_URL = "sqlite:///./test.db"

# engine = the "bridge" between Python and the database
# echo=True → prints all SQL commands (VERY useful for learning/debugging)
engine = create_engine(DATABASE_URL, echo=True)

# SessionLocal = factory that creates database sessions
# A session is how you interact with the database (add, query, delete)
SessionLocal = sessionmaker(bind=engine)

# Base = foundation class for all database models (tables)
# Any class that inherits from Base becomes a database table
Base = declarative_base()