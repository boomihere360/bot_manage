from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base


class Robot(Base):
__tablename__ = "robots"
id = Column(String, primary_key=True, index=True)
name = Column(String, nullable=False)
type = Column(String, nullable=False)
status = Column(String, nullable=False)
battery = Column(Integer, nullable=True)
location = Column(String, nullable=True)
mode = Column(String, nullable=True)
error = Column(Text, nullable=True)
created_at = Column(DateTime(timezone=True), server_default=func.now())
logs = relationship("Log", back_populates="robot")


class Log(Base):
__tablename__ = "logs"
id = Column(Integer, primary_key=True, index=True)
robot_id = Column(String, ForeignKey("robots.id"), nullable=False)
message = Column(Text, nullable=False)
created_at = Column(DateTime(timezone=True), server_default=func.now())
robot = relationship("Robot", back_populates="logs")


class User(Base):
__tablename__ = "users"
id = Column(Integer, primary_key=True, index=True)
username = Column(String, unique=True, index=True, nullable=False)
hashed_password = Column(String, nullable=False)