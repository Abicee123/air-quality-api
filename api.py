from flask import Flask, jsonify
from flask_cors import CORS
import pymongo
import os

app = Flask(__name__)
CORS(app)

# 1. PASTE YOUR CONNECTION STRING HERE
MONGO_URI = "mongodb+srv://muhammedrajabc1_db_user:08jhnaZiPf7dqcvl@cluster0.ixvh55m.mongodb.net/?appName=Cluster0"

print("Connecting to MongoDB Atlas...")
client = pymongo.MongoClient(MONGO_URI)
collection = client["IoT_Environment"]["Sensor_Readings"]

@app.route('/api/data', methods=['GET'])
def get_sensor_data():
    try:
        cursor = collection.find().sort("timestamp", -1).limit(500)
        data = list(cursor)
        for item in data:
            item['_id'] = str(item['_id'])
            if 'timestamp' in item and hasattr(item['timestamp'], 'strftime'):
                item['timestamp'] = item['timestamp'].strftime("%H:%M:%S")
        return jsonify({"status": "success", "data": data})
    except Exception as e:
        print("Error fetching data:", e)
        return jsonify({"status": "error", "message": "Failed to fetch data"}), 500

# This is a health check for the cloud server
@app.route('/', methods=['GET'])
def health_check():
    return "Air Quality API is running perfectly in the cloud!"

if __name__ == '__main__':
    # Cloud servers assign their own ports dynamically. This code catches it.
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)