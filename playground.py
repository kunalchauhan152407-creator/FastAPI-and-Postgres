# python will interact with PostgreSQL without any FastAPI routes or endpoints

# import os
# from dotenv import load_dotenv
# from sqlalchemy import create_engine , text

# # step-1 => Get the URL from .env file
# load_dotenv()
# DATABASE_URL = os.getenv("DATABASE_URL")
# print(DATABASE_URL)

# # step-2 => Engine ->the road to the DATABASE
# engine = create_engine(DATABASE_URL)
# with engine.connect() as conn :
#     version = conn.execute(text("SELECT version")).scalar()
#     print(f"Connected to {version.split(",")[0]}")

# # .all() -> every row
# # .first -> only the first row
# # .scalar() -> only the first value of the first row

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text ,column,String ,Integer,Column
from sqlalchemy.orm import DeclarativeBase , sessionmaker

# Step 1: Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Step 2: Check database URL
if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in .env file")

# Step 3: Create database engine
engine = create_engine(DATABASE_URL)

# Step 4: Connect to database
try:
    with engine.connect() as conn:

        # Execute SQL query
        version = conn.execute(text("SELECT version()")).scalar()

        print("Database connected successfully!")
        print(f"PostgreSQL Version: {version}")

except Exception as e:
    print("Database connection failed!")
    print(f"Error: {e}")

finally:
    engine.dispose()

"""
DeclarativeBase -> SQLALchemy's parent class that give " table powers"
we make OUR OWN base once , and every table inheruts from it.
Like pydantic : BaseModel gioves validations
Base:gives table power"""
class Base(DeclarativeBase):
    pass
class StudentDB(Base):
    __tablename__="student_records"
    id      =Column(String,primary_key=True)
    name    =Column(String(50),nullable=False) 
    age     =Column(Integer,nullable=False)
    course  =Column(String(50),nullable=False)   
    marks   =Column(Integer,nullable=False)   
    email   =Column(String,unique=True,nullable=False)   

# Base -> by this we creatiung our table
# bind = engine ->Attach to : Create the table inside this database
Base.metadata.create_all(bind=engine)


## SESSION => ONE VISIT, OPEN, DO WORK, CLOSE
SessionLocal=sessionmaker(bind=engine)
db=SessionLocal()