from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "university"


client = MongoClient(MONGO_URI)
db = client[DB_NAME]

students_col = db["students"]
courses_col = db["courses"]
grades_col = db["grades"]