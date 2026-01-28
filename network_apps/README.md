# Network Apps - Orchestrated Services

Complete multi-container application with MySQL, FastAPI, and Streamlit running together.

---

## Overview

This docker-compose.yml orchestrates all three services from one place:

```app_structure
┌─────────────┐     ┌─────────────┐     ┌──────────────┐
│   MySQL     │────▶│   FastAPI   │     │  Streamlit   │
│   (3307)    │     │   (8000)    │     │   (8501)     │
└─────────────┘     └─────────────┘     └──────────────┘
       │                   │                    │
       └───────────────────┴────────────────────┘
                  app-network
```

---

## Quick Start

**1. Set up environment variables:**

```bash
cp .env.example .env
nano .env  # Edit with your passwords
```

**2. Start all services:**

```bash
docker compose up -d --build
```

**3. Access the applications:**

- **MySQL:** `mysql -h 127.0.0.1 -P 3307 -u myuser -p`
- **FastAPI Swagger:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Streamlit App:** [http://localhost:8501](http://localhost:8501)

**4. Stop all services:**

```bash
docker compose down
```

---

## Environment Variables

Single `.env` file for all services:

```bash
# MySQL container uses these:
MYSQL_ROOT_PASSWORD=your_root_password
MYSQL_DATABASE=mydatabase
MYSQL_USER=myuser
MYSQL_PASSWORD=your_user_password

# Applications use these to connect:
DB_HOST=mysql-db
DB_PORT=3306
DB_USER=myuser
DB_PASSWORD=your_user_password
DB_NAME=mydatabase
```

**Note:** `DB_USER` and `DB_PASSWORD` should match `MYSQL_USER` and `MYSQL_PASSWORD`

---

## Services

### MySQL (mysql-db)

- **Port:** 3307 (host) → 3306 (container)
- **Volume:** `mysql-data` for persistence
- **Health Check:** Ensures DB is ready before starting apps
- **Init Script:** Runs `mysql/init.sql` on first startup

### FastAPI (fastapi-app)

- **Port:** 8000
- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Depends on:** MySQL (waits for health check)
- **Features:** REST API with CRUD operations

### Streamlit (streamlit-app)

- **Port:** 8501
- **UI:** [http://localhost:8501](http://localhost:8501)
- **Depends on:** MySQL (waits for health check)
- **Features:** Data visualization with refresh button

---

## What Happens When You Run Commands

### `docker compose up -d --build`

**Step-by-step execution:**

1. **Build Phase:**
   - Reads docker-compose.yml
   - Builds mysql image from `./mysql/Dockerfile`
   - Builds fastapi image from `./fast_api/Dockerfile`
   - Builds streamlit image from `./streamlit/Dockerfile`
   - Caches layers for faster subsequent builds

2. **Network Creation:**
   - Creates `app-network` (bridge driver)
   - Assigns IP address range for container communication

3. **Volume Creation:**
   - Creates `mysql-data` volume if it doesn't exist
   - Mounts to MySQL container at `/var/lib/mysql`

4. **MySQL Container Start:**
   - Starts `mysql-db` container
   - Loads environment variables from `.env`
   - **First time only:** Executes `init.sql` from `/docker-entrypoint-initdb.d/`
     - Creates `users` and `posts` tables
     - Inserts sample data
   - **Subsequent times:** Uses existing data from volume
   - Health check runs every 10s: `mysqladmin ping`
   - Status changes: starting → healthy (takes ~20s)

5. **FastAPI Container Start:**
   - Waits for MySQL `condition: service_healthy`
   - Only starts when MySQL health check passes
   - Loads environment variables from `.env`
   - Connects to `mysql-db:3306` via `app-network`
   - Starts uvicorn server on port 8000
   - Swagger UI becomes available

6. **Streamlit Container Start:**
   - Waits for MySQL `condition: service_healthy`
   - Only starts when MySQL health check passes
   - Loads environment variables from `.env`
   - Connects to `mysql-db:3306` via `app-network`
   - Starts streamlit server on port 8501
   - Web UI becomes available

7. **Detached Mode (`-d`):**
   - All containers run in background
   - Terminal returns immediately
   - Containers continue running

**Result:** All three services running and connected via `app-network`

### `docker compose down`

**Step-by-step execution:**

1. **Stop Containers (Graceful Shutdown):**
   - Sends SIGTERM to each container
   - Containers have 10 seconds to shut down gracefully
   - FastAPI: Closes active connections, stops uvicorn
   - Streamlit: Stops streamlit server
   - MySQL: Flushes data to disk, closes connections

2. **Remove Containers:**
   - Deletes container instances
   - Container IDs are freed
   - Running processes terminated

3. **Remove Network:**
   - Disconnects all containers from `app-network`
   - Deletes the network
   - IP addresses released

4. **What's NOT Removed:**
   - Images (still cached for faster restart)
   - Volume `mysql-data` (your database data is safe!)
   - Built images remain for next `up` command

**Result:** Clean shutdown, data persists in volume

### `docker compose down -v`

**Additional step:**

1. **Remove Volumes:**
   - Deletes `mysql-data` volume
   - **ALL DATABASE DATA IS LOST**
   - Next `up` will run `init.sql` again

**Use this when:** You want to completely reset the database

---

## Common Commands

```bash
# Start all services
docker compose up -d --build

# Stop all services (keeps data)
docker compose down

# Stop and remove all data
docker compose down -v

# View logs for all services
docker compose logs -f

# View logs for specific service
docker compose logs -f mysql
docker compose logs -f fastapi
docker compose logs -f streamlit

# Restart specific service
docker compose restart fastapi

# Rebuild specific service
docker compose up -d --build fastapi

# Check status
docker compose ps

# Execute commands in containers
docker compose exec mysql mysql -u root -p
docker compose exec fastapi python
docker compose exec streamlit /bin/bash
```

---

## How It Works

### Single Network

All services connect to `app-network`:

- MySQL is accessible at `mysql-db:3306` from other containers
- FastAPI connects to `mysql-db:3306`
- Streamlit connects to `mysql-db:3306`

### Shared Environment

All services read from the same `.env` file:

- MySQL uses `MYSQL_*` variables
- Apps use `DB_*` variables
- No duplicate configuration

### Dependencies

```yaml
fastapi:
  depends_on:
    mysql:
      condition: service_healthy  # Waits for MySQL health check

streamlit:
  depends_on:
    mysql:
      condition: service_healthy  # Waits for MySQL health check
```

This ensures:

- MySQL starts first
- Apps only start when MySQL is ready
- No connection errors on startup

---

## Project Structure

```project_structure
network_apps/
├── docker-compose.yml       # Orchestrates all services
├── .env                     # Shared secrets (NOT committed)
├── .env.example            # Template (committed)
├── .gitignore              # Ignores .env
├── mysql/
│   ├── Dockerfile
│   ├── init.sql
│   └── ...
├── fast_api/
│   ├── Dockerfile
│   ├── main.py
│   └── ...
└── streamlit/
    ├── Dockerfile
    ├── app.py
    └── ...
```

---

## Troubleshooting

### Services won't start

```bash
# Check logs
docker compose logs

# Check individual service
docker compose logs mysql
```

### Port conflicts

Change ports in docker-compose.yml:

```yaml
ports:
  - "3308:3306"  # Change 3307 to 3308
  - "8001:8000"  # Change 8000 to 8001
  - "8502:8501"  # Change 8501 to 8502
```

### Can't connect to MySQL

- Verify MySQL is healthy: `docker compose ps`
- Check health status should show "healthy"
- If not, check MySQL logs: `docker compose logs mysql`

### Apps can't see new data

- Refresh Streamlit manually (click "Refresh Data" button)
- FastAPI always shows real-time data

### Reset everything

```bash
# Stop and remove everything including data
docker compose down -v

# Start fresh
docker compose up -d --build
```

---

## Advantages of This Setup

**Single Command Management:**

- Start/stop all services together
- No need to cd into different directories
- Consistent environment across all services

**Shared Configuration:**

- One .env file for all services
- No duplicate credentials
- Easy to update passwords

**Proper Dependencies:**

- Apps wait for MySQL to be ready
- Health checks prevent connection errors
- Automatic restart on failure

**Network Isolation:**

- All services on same private network
- Containers communicate by name
- Secure by default

---

## Development Workflow

**Starting work:**

```bash
docker compose up -d --build
```

**Making changes to FastAPI:**

```bash
# Edit code in fast_api/
docker compose up -d --build fastapi
```

**Making changes to Streamlit:**

```bash
# Edit code in streamlit/
docker compose up -d --build streamlit
```

**Stopping work:**

```bash
docker compose down
```

---

## Summary

This orchestrated setup provides:

- **One command** to start/stop all services
- **Shared configuration** via single .env file
- **Proper dependencies** with health checks
- **Easy management** of multi-container app
- **Production-ready** with restart policies

Run `docker compose up -d --build` to start everything!
