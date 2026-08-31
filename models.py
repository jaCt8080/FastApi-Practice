from sqlalchemy import Column,Integer,String,Boolean
from sqlalchemy.sql.expression import null
from .database import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer,primary_key=True,nullable=False)
    Title =Column(String,nullable= False)
    Content=Column(String,nullable=False)
    Published = Column(Boolean,server_default='TRUE',nullable=False)