# database.py
from sqlalchemy import create_engine, Column, Integer, String, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from .config import settings

engine = create_engine(settings.DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class ResearchDB(Base):
    __tablename__ = "research"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    principal_investigator = Column(String, nullable=False)
    datasets = relationship("DatasetDB", back_populates="research")

class DatasetDB(Base):
    __tablename__ = "dataset"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    research_id = Column(Integer, ForeignKey("research.id"))
    research = relationship("ResearchDB", back_populates="datasets")
    experiments = relationship("ExperimentDB", back_populates="dataset")

class ExperimentDB(Base):
    __tablename__ = "experiment"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    dataset_id = Column(Integer, ForeignKey("dataset.id"))
    parameters = Column(Text)
    dataset = relationship("DatasetDB", back_populates="experiments")

# Create tables
Base.metadata.create_all(bind=engine)
