from flask import Flask
from pymongo import MongoClient
import os
import time

app = Flask(__name__)

# Use environment variables from docker-compose
mongo_host = os.environ.get("MONGO_HOST", "mongo")
mongo_port = int(os.environ.get("MONGO_PORT", 27017))

client = MongoClient(f"mongodb://{mongo_host}:{mongo_port}/")

# Wait until Mongo is ready
while True:
    try:
        client.admin.command('ping')
        break
    except:
        print("Waiting for Mongo...")
        time.sleep(1)

db = client.test_db

@app.route("/add-test")
def add_test():
    test_collection = db.test_collection
    test_collection.insert_one({"message": "Hello Mongo!"})
    return "Inserted!"

@app.route("/test-db")
def test_db():
    return str(db.list_collection_names())

@app.route("/show-data")
def show_data():
    test_collection = db.test_collection
    data = list(test_collection.find({}, {"_id": 0}))  # exclude Mongo's _id for simplicity
    return str(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
