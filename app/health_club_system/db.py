
import sqlalchemy as sa

DB_URL = "postgresql+psycopg://student:student@localhost:5432/healthapp"
engine = sa.create_engine(DB_URL)
