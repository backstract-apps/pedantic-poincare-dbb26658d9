

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-38eee0ef7a4d43a2b3df0d75f30066c5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5NDM1MDQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MmUwLTc3MDEtN2JmOC1hOWExLThmYzA1NmE4MjIxOSJdfSwicnciOnsibnMiOlsiMDE5ZDQyZTAtNzcwMS03YmY4LWE5YTEtOGZjMDU2YTgyMjE5Il19fSwicmlkIjoiZjBmZjYwNzMtMjQ0Ny00NjM4LWJlODMtZTdhYTI0OTJhMWQ3In0.mbSZdzuJ5Ave1bwV0C7K2vDAzhpYRddmKgqy8rDeCVvfGxXl5QzvvCriQ99qo5cISxUjNGvGY6o25-oc6vHGDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

