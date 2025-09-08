# Deployment Guide

This guide explains how to deploy the application to a production environment.

## Prerequisites

- A server with Python 3.10+ and Node.js 18+ installed.
- A domain name for the application.
- An SSL certificate for HTTPS.

## Backend Deployment

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/gpt5-financial-analysis.git
    cd gpt5-financial-analysis
    ```

2.  **Install dependencies:**
    ```bash
    uv install
    ```

3.  **Configure environment variables:**
    - Create a `.env` file and add your API keys and other configuration settings.

4.  **Run the application with a process manager:**
    - Use a process manager like `systemd` or `supervisor` to run the FastAPI server.

## Frontend Deployment

1.  **Build the frontend:**
    ```bash
    cd frontend_OpenAI
    npm install
    npm run build
    ```

2.  **Serve the static files:**
    - Use a web server like Nginx or Apache to serve the static files from the `frontend_OpenAI/dist` directory.

## Nginx Configuration

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        root /path/to/frontend_OpenAI/dist;
        try_files $uri /index.html;
    }

    location /api {
        proxy_pass http://127.0.0.1:8000;
    }
}
```
