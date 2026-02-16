import json
import os
import pika
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))
QUEUE_NAME = "user_activity_events"


# -----------------------------
# Request Model
# -----------------------------
class UserActivityEvent(BaseModel):
    user_id: int
    event_type: str
    timestamp: str
    metadata: dict | None = None


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# -----------------------------
# Publish Event
# -----------------------------
@app.post("/api/v1/events/track", status_code=202)
def track_event(event: UserActivityEvent):
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT)
        )
        channel = connection.channel()

        channel.queue_declare(queue=QUEUE_NAME, durable=True)

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE_NAME,
            body=json.dumps(event.dict()),
            properties=pika.BasicProperties(
                delivery_mode=2,  # make message persistent
            ),
        )

        connection.close()

        return {"message": "Event accepted"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
