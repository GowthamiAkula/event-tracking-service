import json
import os
import threading
import pika
import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI
import uvicorn

load_dotenv()

app = FastAPI()

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))

MYSQL_HOST = os.getenv("MYSQL_HOST", "mysql")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", 3306))
MYSQL_USER = os.getenv("MYSQL_USER", "event_user")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "event_password")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "event_db")

QUEUE_NAME = "user_activity_events"


@app.get("/health")
def health():
    return {"status": "consumer running"}


def insert_into_db(event):
    connection = mysql.connector.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE,
    )

    cursor = connection.cursor()

    sql = """
        INSERT INTO user_activities (user_id, event_type, timestamp, metadata)
        VALUES (%s, %s, %s, %s)
    """

    values = (
        event["user_id"],
        event["event_type"],
        event["timestamp"],
        json.dumps(event.get("metadata")),
    )

    cursor.execute(sql, values)
    connection.commit()

    cursor.close()
    connection.close()


def callback(ch, method, properties, body):
    try:
        event = json.loads(body)
        print("Received event:", event)

        insert_into_db(event)

        ch.basic_ack(delivery_tag=method.delivery_tag)

        print("Event stored successfully")

    except Exception as e:
        print("Error processing message:", e)
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)


def start_consumer():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT)
    )
    channel = connection.channel()

    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback)

    print("Consumer started. Waiting for messages...")
    channel.start_consuming()


if __name__ == "__main__":
    consumer_thread = threading.Thread(target=start_consumer)
    consumer_thread.start()

    uvicorn.run(app, host="0.0.0.0", port=8001)
