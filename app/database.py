from sqlalchemy import Column, String, Float, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Database URL - Creates a file named nexus.db in your project folder
SQLALCHEMY_DATABASE_URL = "sqlite:///./nexus.db"

# 2. Create the Engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Create a SessionLocal class (the factory for database connections)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the Base class for our models
Base = declarative_base()

# 5. Define the Database Table (The "Entity" Table)
class DBEntity(Base):
    __tablename__ = "entities"

    uid = Column(String, primary_key=True, index=True)
    source_system = Column(String)
    entity_name = Column(String, index=True)
    category = Column(String)
    confidence_score = Column(Float)

# 6. The get_db generator (Used by FastAPI for Dependency Injection)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()