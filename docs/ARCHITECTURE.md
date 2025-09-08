# Application Architecture

This document describes the architecture of the financial analysis application.

## Components

- **Frontend:** A React-based single-page application (SPA) that provides the user interface.
- **Backend:** A FastAPI server that exposes a RESTful API for the frontend to consume.
- **AI Agent:** A Python-based agent that uses the OpenAI Agents SDK to process natural language queries.
- **Polygon.io API:** An external API that provides real-time and historical stock market data.

## Data Flow

1.  The user interacts with the React frontend to submit a query.
2.  The frontend sends a request to the FastAPI backend.
3.  The backend forwards the query to the AI agent.
4.  The AI agent uses the Polygon.io API to fetch the required financial data.
5.  The agent processes the data and generates a response.
6.  The response is sent back to the backend, which then forwards it to the frontend.
7.  The frontend displays the response to the user.

## Technologies

- **Frontend:** React, Vite, Tailwind CSS
- **Backend:** FastAPI, Python
- **AI:** OpenAI Agents SDK
- **Data:** Polygon.io API
