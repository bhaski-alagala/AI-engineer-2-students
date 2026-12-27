from sqlalchemy import Column, Integer, String

from app.database import Base


class Server(Base):
    __tablename__ = "servers"

    id = Column(Integer, primary_key=True, index=True)
    vmid = Column(Integer, nullable=False, unique=True, index=True)
    hostname = Column(String(255), nullable=False)
    ip_address = Column(String(64), nullable=False)
    role = Column(String(255), nullable=False)
    status = Column(String(32), nullable=False, default="Unknown")


class WebLink(Base):
    __tablename__ = "web_links"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    url = Column(String(1024), nullable=False)
    ip_url = Column(String(1024))
    category = Column(String(100), nullable=False)
    description = Column(String(500), nullable=False)
    vmid = Column(Integer)
    protocol = Column(String(10), default="http")
    port = Column(Integer)
