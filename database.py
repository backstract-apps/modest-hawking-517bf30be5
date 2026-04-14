

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b255a74f95a34f0186a80dd9366730c2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYxNjAyNTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4YjY2LTdjMDEtNzEwNy1hMThmLTAwNmJkNGZlNzRiZiJdfSwicnciOnsibnMiOlsiMDE5ZDhiNjYtN2MwMS03MTA3LWExOGYtMDA2YmQ0ZmU3NGJmIl19fSwicmlkIjoiNzM5OGJiNzktZjM1OC00OWQ2LWEzMGEtMGEwNWEwMjFiZDg3In0.-NaU71pcg3eATefbUVYyjUG3OqH5MAQ8SSO-Ztg9blXPeoSFaB6-XyDtby9_CYqsEjCuUdpCeJgQ244Iyw8oAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

