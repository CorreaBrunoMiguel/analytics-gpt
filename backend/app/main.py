from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import User, Progress, Badge
from app.crud import create_user, authenticate_user
from app.security import create_access_token, get_current_user
from app.schemas import UserCreate


origins = ["http://localhost:5173"]

app = FastAPI(title="Curso Analista de Dados com GPT Humanizada", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    new_user = create_user(db, user.name, user.email, user.password)
    return {"id": new_user.id, "email": new_user.email, "name": new_user.name}

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}

@app.get("/health")
def health():
    db = SessionLocal()
    try:
        users_count = db.query(User).count()
        progress_count = db.query(Progress).count()
        badges_count = db.query(Badge).count()
        total_lives = db.query(Progress).with_entities(func.sum(Progress.lives)).scalar() or 0
        return {
            "status": "ok",
            "users_count": users_count,
            "progress_count": progress_count,
            "badges_count": badges_count,
            "total_lives": total_lives
        }
    finally:
        db.close()

@app.get("/me")
def read_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "name": current_user.name,
        "created_at": current_user.created_at,
    }