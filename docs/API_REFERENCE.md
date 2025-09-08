# API Reference

This document provides a detailed reference for the API endpoints.

## Base URL

`/api/v1`

## Authentication

An API key is required for all requests. Include the key in the `Authorization` header:

`Authorization: Bearer YOUR_API_KEY`

## Endpoints

### `GET /stock/market-status`

**Description:** Get the current status of the stock market.

**Responses:**

- `200 OK`
  ```json
  {
    "status": "open",
    "market_time": "2025-09-07T10:00:00Z"
  }
  ```

### `GET /stock/ticker-details/{ticker}`

**Description:** Get details for a specific stock ticker.

**Parameters:**

- `ticker` (string, required): The stock ticker symbol.

**Responses:**

- `200 OK`
  ```json
  {
    "ticker": "AAPL",
    "name": "Apple Inc.",
    "market_cap": 3000000000000
  }
  ```

### `GET /stock/aggregates/{ticker}`

**Description:** Get aggregate data for a stock ticker.

**Parameters:**

- `ticker` (string, required): The stock ticker symbol.

**Responses:**

- `200 OK`
  ```json
  {
    "ticker": "AAPL",
    "open": 150.0,
    "high": 155.0,
    "low": 149.0,
    "close": 154.5
  }
  ```

### `POST /chat`

**Description:** Send a natural language query to the AI agent.

**Request Body:**

- `query` (string, required): The user's query.

**Responses:**

- `200 OK`
  ```json
  {
    "response": "The current price of Apple is $154.50."
  }
  ```
