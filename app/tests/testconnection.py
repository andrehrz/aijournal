from sqlalchemy import text
from app.db.session import SessionLocal

def test_db_connection():
    db = SessionLocal()  # create a session
    try:
        result = db.execute(text("SELECT 1"))  # SQLAlchemy 2.x requires text()
        print("DB connection works:", result.scalar())
    finally:
        db.close()  # always close the session

if __name__ == "__main__":
    test_db_connection()

