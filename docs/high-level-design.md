
---

## 1. Microservice Specifications

### 1.0 Overall System Architecture
![alt text](image-1.png)

### 1.1 Authentication & User Service
* **Role:** Manages user identity, JWT generation/validation, session security, saved favorite places, and dietary preferences.
* **Storage:** Relational SQL Database (PostgreSQL) ensuring ACID compliance and strict transactional data integrity.

### 1.2 Location Service
* **Role:** Acts as a stateless wrapper around external geospatial APIs (e.g., Google Places / Mapbox). Converts user `(latitude, longitude)` coordinates into a structured list of nearby food establishments.
* **Storage:** None (Stateless Proxy).

### 1.3 Food Listing AI Service
* **Role:** Serves as the primary data owner and read layer for processed food insights. It checks for existing venue summaries before triggering background AI agents.
* **Databases:**
  * **Redis (In-Memory Cache & Event Broker):** Serves cached JSON summaries in sub-milliseconds ($<1\text{ ms}$) and manages async message channels.
  * **MongoDB (Main Persistent Store):** Stores complete, un-normalized BSON documents containing place metadata, signature dishes, sentiment breakdowns, and raw reviews.

### 1.4 AI Agent Service
* **Role:** An asynchronous background orchestrator that executes web crawling tools (via APIs like Tavily/Serper) and runs LLM prompt chains to extract structured JSON summaries.
* **Communication:** Operates asynchronously via Redis Pub/Sub events.

### 1.5 External Tools used
* Database: MongoDB, Redis, PostgresSQL
* Messaging: RabbitMQ, Kafka for exploration

---