

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5d96fa8f0792464c816c193f5a2ed6e0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NzUxMjYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZWNkLTA3MDEtNzUxZS1hOWZkLWI3ZDNkMmFjZTYwNSJdfSwicnciOnsibnMiOlsiMDE5ZDNlY2QtMDcwMS03NTFlLWE5ZmQtYjdkM2QyYWNlNjA1Il19fSwicmlkIjoiY2ZlNjEyNzEtNzIxYi00ZTljLTk2NTAtN2FjODZkN2E1Nzk0In0.In0-gvebIbkv2_-5NXUHrVdYvNCYayVdxG9cMnxgm3kaeC3gQqjibu3wvnt8U8ZEiokHg7dSnk947MUpjm8LCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

