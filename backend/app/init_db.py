from app.db import engine, Base
from app.models import User

def init_db():
    Base.metadata.create_all(bind=engine)
    print("Banco Inicializado!")

if __name__ == "__main__":
    init_db()
