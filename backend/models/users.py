from sqlalchemy import Column, String, DateTime
from config.setup_database import Base
import uuid as uuid
from datetime import datetime

class Users(Base):
    __tablename__ = "users"
    id = Column(uuid.UUID(as_uuid = True), primary_key = True, default = uuid.uuid4())
    name = Column(String, nullable = False)
    email = Column(String, nullable = False, unique = True)
    phone = Column(String, nullable = True, unique = True)
    google_id = Column(String, nullable = True)
    apple_id = Column(String, nullable = True)
    password = Column(String, nullable = True)
    created_at = Column(DateTime, nullable = False, default = datetime.now())
    updated_at = Column(DateTime, nullable = False, default = datetime.now())
