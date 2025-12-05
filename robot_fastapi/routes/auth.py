from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import schemas
from app.db.session import get_db
from app.models import models
from app.core.security import create_access_token, get_password_hash, verify_password


router = APIRouter()


@router.post("/register", response_model=schemas.Token)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
existing = db.query(models.User).filter(models.User.username == user.username).first()
if existing:
raise HTTPException(status_code=400, detail="Username already registered")
hashed = get_password_hash(user.password)
u = models.User(username=user.username, hashed_password=hashed)
db.add(u)
db.commit()
db.refresh(u)
token = create_access_token({"sub": u.username})
return {"access_token": token}


@router.post("/token", response_model=schemas.Token)
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
u = db.query(models.User).filter(models.User.username == user.username).first()
if not u or not verify_password(user.password, u.hashed_password):
raise HTTPException(status_code=401, detail="Invalid credentials")
token = create_access_token({"sub": u.username})
return {"access_token": token}