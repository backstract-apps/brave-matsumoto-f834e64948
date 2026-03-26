

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f4e3293b6c864bff8fe64e6ecde2f280-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ1MjE1NDQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyOWI5LWNlMDEtNzliZi1hODdiLWNjZWJiMjhhNmM3ZiJdfSwicnciOnsibnMiOlsiMDE5ZDI5YjktY2UwMS03OWJmLWE4N2ItY2NlYmIyOGE2YzdmIl19fSwicmlkIjoiM2Y2OTg0ZTItNjU0Yi00YjA3LWEyNmItODJiOTUxN2FlNzIzIn0.Dy2x-8-FUPD_n5gaw4-87MgTrGVUDDLAbK-MErRXcgxe35Xqh50EIxgNsskiQZuNeWC6h9TZHfjgp3q_YCW3AA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

