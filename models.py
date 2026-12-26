import json
from sqlalchemy import (

    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    JSON
)
from sqlalchemy.orm import relationship
from database import Base


class Brand(Base):
    __tablename__ = "brands"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

class Rubber(Base):
    __tablename__ = "rubbers"

    id = Column(Integer, primary_key=True)
    model_name = Column(String, nullable=False)
    hardness = Column(JSON)
    rubber_type = Column(String)
    thickness = Column(JSON)
    brand_id = Column(Integer, ForeignKey("brands.id"))
    brand = relationship("Brand")

class Blade(Base):
    __tablename__ = "blades"

    id = Column(Integer, primary_key=True)
    model_name = Column(String, nullable=False)
    ply = Column(Integer)
    outer_veneer = Column(String)
    first_material = Column(String)
    second_material = Column(String)
    core_material = Column(String)
    weight = Column(String)
    thickness = Column(JSON)
    handle_type = Column(JSON)

    brand_id = Column(Integer, ForeignKey("brands.id"))
    brand = relationship("Brand")
