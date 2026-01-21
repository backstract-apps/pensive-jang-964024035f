

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-00b5bf1176504bc987eed1fef97c9cb4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjkwMDI2MDcsInAiOnsicm9hIjp7Im5zIjpbIjcyZWEwNThjLTJmNzctNDdjYi1iNDViLWQ3NDBjMjdmZTM5OSJdfSwicnciOnsibnMiOlsiNzJlYTA1OGMtMmY3Ny00N2NiLWI0NWItZDc0MGMyN2ZlMzk5Il19fSwicmlkIjoiNDM5ODllMGMtZDc3MC00ODc1LWE5MzctMmVjNmFmYzlmMWJkIn0.yVLhdBFNpg7sfXZLg1-YhhOBz8YbC8GGc92VKLpea9cyllnapaRXOlGDI1432I53-2ihqqQFwgPXqUSYUXWgCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

