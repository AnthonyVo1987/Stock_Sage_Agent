# API Documentation

This document provides a comprehensive overview of the API endpoints available in the application.

## Endpoints

### `/api/v1/stock/market-status`

- **Method:** `GET`
- **Description:** Retrieves the current status of the stock market (e.g., open, closed, holidays).
- **Responses:**
  - `200 OK`: Returns the market status.
  - `500 Internal Server Error`: If there is an issue fetching the data.

### `/api/v1/stock/ticker-details/{ticker}`

- **Method:** `GET`
- **Description:** Fetches detailed information for a specific stock ticker.
- **Parameters:**
  - `ticker` (path): The stock ticker symbol (e.g., `AAPL`).
- **Responses:**
  - `200 OK`: Returns the ticker details.
  - `404 Not Found`: If the ticker is not found.
  - `500 Internal Server Error`: If there is an issue fetching the data.

### `/api/v1/stock/aggregates/{ticker}`

- **Method:** `GET`
- **Description:** Retrieves aggregate stock data (e-g., open, high, low, close) for a given ticker.
- **Parameters:**
  - `ticker` (path): The stock ticker symbol.
- **Responses:**
  - `200 OK`: Returns the aggregate data.
  - `404 Not Found`: If the ticker is not found.
  - `500 Internal Server Error`: If there is an issue fetching the data.

### `/api/v1/chat`

- **Method:** `POST`
- **Description:** Handles natural language queries for financial analysis.
- **Request Body:**
  ```json
  {
    "query": "What is the current price of Apple?"
  }
  ```
- **Responses:**
  - `200 OK`: Returns the response from the AI agent.
  - `400 Bad Request`: If the request body is invalid.
  - `500 Internal Server Error`: If there is an issue processing the query.
