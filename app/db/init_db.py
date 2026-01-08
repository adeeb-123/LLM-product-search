from app.db.postgres import engine
from app.models.product import Base

def init_db():
    Base.metadata.create_all(bind=engine)
