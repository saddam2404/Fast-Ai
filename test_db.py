from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:saddamks123@localhost:5433/task_manager"

engine = create_engine(DATABASE_URL)

try:
    connection = engine.connect()
    print("Database Connected Successfully!")
    connection.close()
except Exception as e:
    print("Connection Failed")
    print(e)