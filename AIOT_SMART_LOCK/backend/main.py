from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

@app.get("/")
def home():
    return {
        "system": "AIoT Smart Lock",
        "status": "running"
    }

@app.post("/telemetry")
def receive_telemetry(data: dict):

    print("Telemetry received:")
    print(data)

    return {
        "message": "Telemetry received",
        "time": str(datetime.now())
    }