from sqlalchemy.orm import Session
from app.models import models
from app.schemas import schemas




def create_robot(db: Session, robot_in: schemas.RobotCreate):
existing = db.query(models.Robot).filter(models.Robot.id == robot_in.id).first()
if existing:
return None
r = models.Robot(
id=robot_in.id,
name=robot_in.name,
type=robot_in.type,
status=robot_in.status
)
db.add(r)
db.commit()
db.refresh(r)
return r




def update_robot(db: Session, robot_id: str, update: schemas.RobotUpdate):
r = db.query(models.Robot).filter(models.Robot.id == robot_id).first()
if not r:
return None
for key, value in update.dict(exclude_unset=True).items():
setattr(r, key, value)
db.add(r)
db.commit()
db.refresh(r)
return r




def get_robot(db: Session, robot_id: str):
return db.query(models.Robot).filter(models.Robot.id == robot_id).first()




def get_all_robots(db: Session):
return db.query(models.Robot).all()




def create_log(db: Session, log_in: schemas.LogCreate):
r = db.query(models.Robot).filter(models.Robot.id == log_in.robot_id).first()
if not r:
return None
l = models.Log(robot_id=log_in.robot_id, message=log_in.message)
db.add(l)
db.commit()
db.refresh(l)
return l




def get_logs(db: Session, robot_id: str):
return db.query(models.Log).filter(models.Log.robot_id == robot_id).all()