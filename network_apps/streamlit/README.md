# Streamlit MySQL Viewer

A simple Streamlit application that displays users and posts from the MySQL database. Demonstrates how multiple applications can connect to the same MySQL container via Docker networks.

---

## Features

- **Real-time Data Display** - Shows users and posts in clean tables
- **Tabbed Interface** - Easy navigation between Users and Posts
- **Connection Status** - Visual indicator of MySQL connectivity
- **Docker Networking** - Connects via `mysql_mysql-network`
- **Secure Configuration** - Uses `.env` file for credentials

---

## Quick Start

**1. Make sure MySQL is running:**

```bash
cd ../mysql
docker compose up -d
```

**2. Set up environment variables:**

```bash
cd ../streamlit
cp .env.example .env
nano .env  # Edit with your MySQL credentials
```

**3. Start the Streamlit application:**

```bash
docker compose up -d --build
```

**4. Access the app:**

Open your browser and go to:

- **Streamlit App:** [http://localhost:8501](http://localhost:8501)

---

## How It Works

### Three Apps, One Database

This demonstrates the power of Docker networking:

```app_structure
┌─────────────┐     ┌──────────────┐     ┌───────────────┐
│   MySQL     │────▶│   FastAPI    │     │  Streamlit    │
│ Container   │     │  Container   │     │  Container    │
│ (mysql-db)  │◀────┤ (fastapi-app)│     │(streamlit-app)│
│             │     │              │     │               │
│  Port 3306  │────▶│  Port 8000   │     │  Port 8501    │
└─────────────┘     └──────────────┘     └───────────────┘
       │                   │                    │
       └───────────────────┴────────────────────┘
              mysql_mysql-network
```

**All three containers:**

- Connect to the same MySQL database
- Use the same Docker network (`mysql_mysql-network`)
- Access MySQL via container name `mysql-db`
- Use internal port `3306` (not host port `3307`)

### Network Configuration

```yaml
networks:
  mysql_mysql-network:
    external: true  # Uses existing network from MySQL
```

**Key points:**

- No need to create the network - MySQL already created it
- All containers join the same network
- Containers can find each other by name
- Host machine accesses via `localhost:8501`
- Container-to-container uses internal ports

---

## What You'll See

### Users Tab

- Table showing all users with:
  - ID
  - Username
  - Email
  - Created timestamp
- Total user count

### Posts Tab

- Table showing all posts with:
  - Post ID
  - Title
  - Content
  - Author username (joined from users)
  - Created timestamp
- Total post count

---

## Environment Variables

All sensitive configuration is stored in `.env` file (not committed):

| Variable      | Example      | Description          |
| ------------- | ------------ | -------------------- |
| `DB_HOST`     | `mysql-db`   | MySQL container name |
| `DB_PORT`     | `3306`       | Internal MySQL port  |
| `DB_USER`     | `myuser`     | MySQL username       |
| `DB_PASSWORD` | `mypassword` | MySQL password       |
| `DB_NAME`     | `mydatabase` | Database name        |

**Must match the values from your MySQL `.env` file!**

---

## Development

### Run locally (without Docker)

**1. Install dependencies:**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**2. Set environment variables:**

```bash
export DB_HOST=127.0.0.1
export DB_PORT=3307  # Host port for local development
export DB_USER=myuser
export DB_PASSWORD=mypassword456
export DB_NAME=mydatabase
```

**3. Run the app:**

```bash
streamlit run app.py
```

Access at [http://localhost:8501](http://localhost:8501)

### View logs

```bash
# View live logs
docker compose logs -f

# View only Streamlit logs
docker logs -f streamlit-app
```

### Rebuild after changes

```bash
docker compose down
docker compose up -d --build
```

---

## Troubleshooting

### Can't connect to MySQL

**Check if MySQL is running:**

```bash
cd ../mysql
docker compose ps
```

**Verify network exists:**

```bash
docker network ls | grep mysql_mysql-network
```

**Check Streamlit logs:**

```bash
docker logs streamlit-app
```

### Port 8501 already in use

**Change the port in docker-compose.yml:**

```yaml
ports:
  - "8502:8501"  # Use 8502 on host
```

Then access at [http://localhost:8502](http://localhost:8502)

### Data not showing

**Verify MySQL has data:**

```bash
docker exec -it mysql-db mysql -u root -p
```

```sql
USE mydatabase;
SELECT * FROM users;
SELECT * FROM posts;
```

If tables are empty, the initialization script may not have run. See MySQL README for troubleshooting.

---

## Project Structure

```project_structure
streamlit/
├── app.py              # Streamlit application
├── requirements.txt    # Python dependencies
├── Dockerfile         # Container build instructions
├── docker-compose.yml # Service orchestration (no secrets!)
├── .env               # Your actual credentials (NOT committed)
├── .env.example       # Template for environment variables (committed)
├── .gitignore        # Ignores .env and cache
└── README.md         # This file
```

---

## Useful Commands

```bash
# Start
docker compose up -d --build

# Stop
docker compose down

# View logs
docker compose logs -f

# Restart
docker compose restart

# Shell access
docker exec -it streamlit-app /bin/bash
```

---

## Understanding the Networking

This is the **third application** connecting to the same MySQL database:

1. **MySQL** (`mysql-db`) - The database container
2. **FastAPI** (`fastapi-app`) - REST API with Swagger UI
3. **Streamlit** (`streamlit-app`) - Data visualization app

**They all:**

- Use the same `mysql_mysql-network`
- Connect to `mysql-db:3306`
- Read from the same database tables
- Are isolated from each other (except via the database)

**Network Naming:**

- Network is named `mysql_mysql-network` (not just `mysql-network`)
- Format is `{project-folder}_{network-name}`
- Must use full name when referencing as `external: true`

---

## Summary

This Streamlit app demonstrates:

- **Simple Docker networking** - How apps connect to shared MySQL
- **Real-time data display** - Live tables from database
- **Secure credentials** - `.env` file pattern
- **Container communication** - Three apps, one network
- **Easy deployment** - Single command to start

Perfect for understanding how Docker networks enable multi-container applications!

Access at [http://localhost:8501](http://localhost:8501) to see your data!
