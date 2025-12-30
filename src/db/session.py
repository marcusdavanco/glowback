import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

PROJECT_ROOT = os.path.dirname(
  os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
  )
)
DB_PATH = os.path.join(PROJECT_ROOT, 'data', 'database.db')
DATABASE_URL = f'sqlite:///{DB_PATH}'

engine = create_engine(
  DATABASE_URL,
  echo=True,
)
SessionLocal = sessionmaker(
  bind=engine,
  autoflush=False
)
