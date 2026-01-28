# Flask App: Dockerized Web Server

A simple Flask web application running inside a Docker container.

## What This Project Does

This project demonstrates how to containerize a Flask web application with dependencies. When you run the container, it starts a web server with three routes you can visit in your browser.

## Files

- `app.py` - Flask application with three routes
- `Dockerfile` - Instructions for building the Docker image
- `requirements.txt` - Python dependencies (Flask)

## Routes

| Route | Response |
| ----- | -------- |
| `/` | "Hello, Dockerized Flask!" |
| `/about` | "This is a simple Flask app running inside a Docker container." |
| `/contact` | "Contact us at <contact@example.com>" |

## Understanding the Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD [ "python", "app.py" ]
```

| Line | What It Does |
| ---- | ------------ |
| `FROM python:3.11-slim` | Uses a lightweight Python 3.11 image as the base. |
| `WORKDIR /app` | Sets `/app` as the working directory inside the container. |
| `COPY . /app` | Copies all files from the current folder into the container. |
| `RUN pip install ...` | Installs Python dependencies from requirements.txt. |
| `EXPOSE 5000` | Documents that the container listens on port 5000. |
| `CMD ["python", "app.py"]` | Runs the Flask app when the container starts. |

## How to Run

1. Build the Docker image:

   ```bash
   docker build -t flask-app-image .
   ```

2. Run the container:

   ```bash
   docker run -p 5000:5000 --name flask-container flask-app-image
   ```

3. Open your browser and visit: `http://localhost:5000`
