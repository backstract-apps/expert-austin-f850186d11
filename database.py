

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d8eb214d315647efaec9a82a75c42db2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAzNTUyNzMsInAiOnsicm9hIjp7Im5zIjpbIjJmNzM2NzcwLTUyMjQtNDVkOS05NDA2LTVhMjEwNzIzYjZjZiJdfSwicnciOnsibnMiOlsiMmY3MzY3NzAtNTIyNC00NWQ5LTk0MDYtNWEyMTA3MjNiNmNmIl19fSwicmlkIjoiZTk5NDIzNTgtYjVkMS00YmI1LWIzMTQtYjVmZTgwMWRiZTRkIn0.Rw9KCB-dv4ooLQ1KA9l0Uf9KXapOMeI1tnVwWj-I6g6PRs1q3RDn_oIVpSxKrimazvJMTEjHQbo-hNQw3lerCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

