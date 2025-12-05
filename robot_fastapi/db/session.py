from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings


engine = create_engine(
settings.DATABASE_URL,
connect_args={"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()




def init_db():
# Import models here so that they are registered with SQLAlchemy's metadata
from app.models import models
Base.metadata.create_all(bind=engine)




def get_db():
db = SessionLocal()
try:
yield db
finally:
db.close()