from app.core.config import DATABASE_URL
from sqlalchemy.orm import sessionmaker,create_engine
from sqlalchemy.orm import declarative_base
Base = declarative_base()
engine=create_engine(DATABASE_URL)
sessionlocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()




