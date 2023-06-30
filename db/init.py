from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.database import engine
from apps.user.models import User, Base
from apps.openstack.models import *


def create_tables():
    # 创建所有继承自Base类的ORM映射类对应的表，如果表已经存在则不执行
    Base.metadata.create_all(bind=engine, checkfirst=True)
