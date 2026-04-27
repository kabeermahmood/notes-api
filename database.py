from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Connection string for your local Docker PostgreSQL instance
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:password@localhost:5432/learning"

# The engine is responsible for establishing the connection
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# SessionLocal is what we will use to actually query the database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# All our database models will inherit from this Base class
Base = declarative_base()