# 📈 High-Performance Stock API

A lightning-fast REST API built with **FastAPI** and **PostgreSQL** to serve real-time stock market data.

![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Supabase-blue?logo=postgresql)
![Python](https://img.shields.io/badge/Python-3.12-yellow?logo=python)

## ⚡ Overview

This project implements a high-performance microservice architecture. It exposes a RESTful interface for the stock data pipeline, allowing frontend applications to retrieve, filter, and manage stock prices with millisecond latency.

### Architecture

```mermaid
graph LR
    Client[Frontend / Mobile App] <-->|JSON/HTTP| API[FastAPI Service]
    API <-->|SQL| DB[(Supabase PostgreSQL)]
```

## 🚀 Key Features

- **High Performance** - Built on Starlette and Pydantic for blazing fast speeds.
- **Auto-Documentation** - Interactive Swagger UI (`/docs`) and ReDoc (`/redoc`).
- **Type Safety** - Full Pydantic model validation for requests and responses.
- **CRUD Operations** - Complete Create, Read, Delete capabilities.
- **Real-Time Data** - Serves live market data fetched from Yahoo Finance.

## 🛠️ Tech Stack

- **Framework**: FastAPI (Python)
- **Server**: Uvicorn (ASGI)
- **Database**: PostgreSQL (via Supabase)
- **Driver**: psycopg2-binary

## 📦 Installation

```bash
# Clone the repo
git clone https://github.com/yourusername/stock-api.git
cd stock-api

# Install dependencies
pip install fastapi uvicorn psycopg2-binary python-dotenv

# Configure Environment
# Create a .env file with your Supabase URL:
# DATABASE_URL=postgresql://user:pass@host:5432/db
```

## 🏃 Usage

Start the high-performance server:

```bash
python main.py
```

Access the interactive API docs at:
👉 **http://localhost:8000/docs**

## 🔌 Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/stocks` | Retrieve all stock prices (with pagination) |
| `GET` | `/stocks/latest` | Get the most recent price for each symbol |
| `POST` | `/stocks` | Ingest a new stock price datapoint |
| `DELETE` | `/stocks/{id}` | Remove a record |

## 🔮 Future Roadmap

- [ ] Add JWT Authentication (OAuth2)
- [ ] Implement Redis Caching for sub-millisecond reads
- [ ] Dockerize for containerized deployment
- [ ] Add GraphQL support with Strawberry

## 📄 License

MIT License.
