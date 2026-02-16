# Event-Driven User Activity Tracking Service

## Overview

This project implements an event-driven microservices architecture to track user activities such as login, logout, and page views.

The system follows a producer-consumer pattern using RabbitMQ as a message broker and MySQL as the data store.

Architecture:

Client → Producer API → RabbitMQ → Consumer Service → MySQL

---

## Technologies Used

- Python
- FastAPI
- RabbitMQ
- MySQL
- Docker & Docker Compose

---

## Project Structure

event-tracking-service/
│
├── producer-service/
├── consumer-service/
├── db/
│   └── init.sql
├── docker-compose.yml
├── .env
├── .env.example
└── README.md

---

## How to Run

### 1. Start Services

docker compose up --build -d

### 2. Check Running Containers

docker ps

### 3. Verify Health Endpoints

Producer:
http://localhost:8000/health

Consumer:
http://localhost:8001/health

RabbitMQ UI:
http://localhost:15672
Username: guest
Password: guest

---

## API Endpoint

### POST /api/v1/events/track

Request Body:

{
  "user_id": 123,
  "event_type": "login",
  "timestamp": "2026-02-16T12:00:00",
  "metadata": {
    "ip_address": "192.168.1.1"
  }
}

Response:
202 Accepted

---

## Testing Example

Valid request:

curl -X POST http://localhost:8000/api/v1/events/track \
-H "Content-Type: application/json" \
-d '{ "user_id": 1, "event_type": "login", "timestamp": "2026-02-16T12:00:00" }'

Invalid request (missing user_id):

Returns validation error (422).

---

## Database Verification

docker exec -it event_mysql mysql -u root -prootpassword

USE event_db;
SELECT * FROM user_activities;

---

## Features Implemented

- Event-driven architecture
- Asynchronous message processing
- Durable RabbitMQ queue
- Persistent MySQL storage
- Schema validation
- Error handling
- Health checks for all services
- Dockerized deployment
- Environment variable configuration

---

## Core Requirements Satisfied

- RESTful API endpoint
- Asynchronous processing
- Message queue integration
- Database persistence
- Proper error handling
- Health checks
- Docker Compose orchestration
- Environment variable usage
