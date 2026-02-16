# Event-Driven User Activity Tracking Service

## Overview

This project implements a fully containerized **event-driven microservices architecture** to track user activities such as login, logout, and page views.

The system follows the **Producer–Consumer pattern** using RabbitMQ as the message broker and MySQL as the persistent data store.

It demonstrates asynchronous processing, service decoupling, durable messaging, and container orchestration using Docker Compose.

---

## Architecture Diagram

```
+--------+       +------------+       +-------------+       +-----------+
| Client | --->  | Producer   | --->  |  RabbitMQ   | --->  | Consumer  |
+--------+       +------------+       +-------------+       +-----------+
                                                                  |
                                                                  v
                                                             +-----------+
                                                             |  MySQL    |
                                                             +-----------+
```

### Flow Explanation

1. Client sends user activity event to Producer API.
2. Producer validates request and publishes event to RabbitMQ.
3. Consumer listens to the queue asynchronously.
4. Consumer processes and stores event into MySQL.
5. Health checks ensure all services are operational.

---

## Technologies Used

* **Python**
* **FastAPI**
* **RabbitMQ**
* **MySQL**
* **Docker**
* **Docker Compose**

---

## Project Structure

```
event-tracking-service/
│
├── producer-service/
│   ├── src/
│   ├── Dockerfile
│   └── requirements.txt
│
├── consumer-service/
│   ├── src/
│   ├── Dockerfile
│   └── requirements.txt
│
├── db/
│   └── init.sql
│
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Prerequisites

* Docker Desktop installed
* Git installed
* Ports 8000, 8001, 5672, 15672, 3307 available

---

## How to Run

### 1. Clone the Repository

```
git clone https://github.com/your-username/event-tracking-service.git
cd event-tracking-service
```

### 2. Start All Services

```
docker compose up --build -d
```

### 3. Check Running Containers

```
docker ps
```

You should see:

* event_mysql
* event_rabbitmq
* event_producer
* event_consumer

---

## Health Checks

Producer:

```
http://localhost:8000/health
```

Consumer:

```
http://localhost:8001/health
```

RabbitMQ UI:

```
http://localhost:15672
```

Username: `guest`
Password: `guest`

---

## API Endpoint

### POST `/api/v1/events/track`

### Request Body

```json
{
  "user_id": 123,
  "event_type": "login",
  "timestamp": "2026-02-16T12:00:00",
  "metadata": {
    "ip_address": "192.168.1.1"
  }
}
```

### Response

```
202 Accepted
```

---

## Testing Example

### Valid Request

```
curl -X POST http://localhost:8000/api/v1/events/track \
-H "Content-Type: application/json" \
-d '{ 
  "user_id": 1, 
  "event_type": "login", 
  "timestamp": "2026-02-16T12:00:00" 
}'
```

### Invalid Request (Missing user_id)

Returns validation error (422 Unprocessable Entity).

---

## Database Verification

```
docker exec -it event_mysql mysql -u root -prootpassword
```

Inside MySQL:

```
USE event_db;
SELECT * FROM user_activities;
```

---

## Features Implemented

* Event-driven architecture
* Asynchronous message processing
* Durable RabbitMQ queue
* Persistent MySQL storage
* Request schema validation (Pydantic)
* Proper error handling
* Health checks for all services
* Dockerized deployment
* Environment variable configuration
* Dependency management with Docker Compose

---

## Core Requirements Satisfied

* RESTful API endpoint
* Asynchronous processing using message queue
* Reliable message delivery
* Database persistence
* Error handling and validation
* Health monitoring endpoints
* Full Docker Compose orchestration
* Environment-based configuration

---
