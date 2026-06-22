from pymongo import MongoClient

MONGO_URI = "mongodb+srv://priyanshi123:pt123@cluster0.z9oqzpc.mongodb.net/?appName=Cluster0"

try:
    client = MongoClient(MONGO_URI)
    client.admin.command("ping")
    print("✅ MongoDB Connected")
except Exception as e:
    print("❌ MongoDB Error:", e)

db = client["jobtracker"]
jobs_collection = db["jobs"]