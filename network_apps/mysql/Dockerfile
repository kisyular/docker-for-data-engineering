# Pull the official MySQL image from the Docker Hub
FROM mysql:8.0

# Copy the initialization script to the Docker entrypoint directory
# This script will run automatically when the container starts for the first time
COPY init.sql /docker-entrypoint-initdb.d/

# Expose the default MySQL port, let's use 3307 to avoid conflicts
EXPOSE 3307

# Note: Environment variables (passwords, database name, etc.) are set via
# docker-compose.yml or .env file for security and flexibility