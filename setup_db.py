from database import engine, SessionLocal, Base
from models import Note

def setup():
    # 1. Create all tables in the database (Translates your Python class into a SQL CREATE TABLE command)
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)

    # 2. Open a session to interact with the database
    db = SessionLocal()
    
    # 3. Check if notes already exist to avoid duplicates
    if db.query(Note).count() == 0:
        print("Seeding database with 5 sample notes...")
        sample_notes = [
            Note(title="First Note", content="Testing the SQLAlchemy connection!"),
            Note(title="FastAPI Reminders", content="Always use Pydantic models for request validation."),
            Note(title="Docker Commands", content="docker ps, docker stop, docker rm"),
            Note(title="Project Ideas", content="Build an automated YouTube script generator."),
            Note(title="Grocery List", content="Coffee, Apples, Bread, Milk")
        ]
        
        # Add the notes to the session and commit them to the database
        db.add_all(sample_notes)
        db.commit()
        print("Successfully inserted 5 sample notes!")
    else:
        print("Database already contains data. Skipping seed.")
        
    db.close()

if __name__ == "__main__":
    setup()