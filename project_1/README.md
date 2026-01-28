# Project 1: Hello Docker

A simple Python application containerized with Docker.

## What This Project Does

This project demonstrates the basics of Docker by running a Python script inside a container. When you build and run the Docker image, it prints "Hello from docker!" to the console.

## Files

- `app.py` - Python script that prints a greeting message
- `Dockerfile` - Instructions for building the Docker image

## Understanding the Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . /app
CMD [ "python", "app.py" ]
```

| Line | What It Does |
| ---- | ------------ |
| `FROM python:3.11-slim` | Uses a lightweight Python 3.11 image as the base. This gives us Python pre-installed. |
| `WORKDIR /app` | Sets `/app` as the working directory inside the container. |
| `COPY . /app` | Copies all files from the current folder into the container's `/app` directory. |
| `CMD ["python", "app.py"]` | Tells Docker to run `python app.py` when the container starts. |

## How to Run

1. Build the Docker image:

   ```bash
   docker build -t hello-docker .
   ```

2. Run the container:

   ```bash
   docker run --name hello-docker-container hello-docker
   ```

You should see the output: `Hello from docker!`
