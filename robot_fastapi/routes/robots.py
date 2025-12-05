from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas import schemas
from app.db.session import get_db
from app.services import robot_service
from app.utils.deps import get_current_user


router = APIRouter()


@router.post("/", response_model=schemas.RobotOut, status_code=status.HTTP_201_CREATED)
def register_robot(robot: schemas.RobotCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
r = robot_service.create_robot(db, robot)
if not r:
raise HTTPException(status_code=400, detail="Robot already exists")
return r


@router.put("/{robot_id}", response_model=schemas.RobotOut)
def update_robot(robot_id: str, update: schemas.RobotUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
r = robot_service.update_robot(db, robot_id, update)
if not r:
raise HTTPException(status_code=404, detail="Robot not found")
return r


@router.get("/", response_model=list[schemas.RobotOut])
def list_robots(db: Session = Depends(get_db), user=Depends(get_current_user)):
return robot_service.get_all_robots(db)


@router.get("/{robot_id}", response_model=schemas.RobotOut)
def get_robot(robot_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
r = robot_service.get_robot(db, robot_id)
if not r:
raise HTTPException(status_code=404, detail="Robot not found")
return r


@router.post("/logs", response_model=schemas.LogOut, status_code=status.HTTP_201_CREATED)
def create_log(log: schemas.LogCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
l = robot_service.create_log(db, log)
if not l:
raise HTTPException(status_code=404, detail="Robot not found")
return l


@router.get("/{robot_id}/logs", response_model=list[schemas.LogOut])
def get_logs(robot_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
return robot_service.get_logs(db, robot_id)