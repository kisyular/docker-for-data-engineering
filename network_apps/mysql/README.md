# MySQL Docker Container

A production-ready MySQL 8.0 database running in Docker with proper security practices, persistent storage, and automatic initialization.

---

## How Database Setup Works in Docker

### The Universal Database Setup Pattern

**When setting up ANY database in Docker (MySQL, PostgreSQL, MongoDB, etc.), you always follow the same pattern:**

1. Create a docker-compose.yml file    ← Configuration
2. Create a .env file                  ← Secrets (passwords)
3. Run: docker compose up -d           ← Start the database

**That's it!** This pattern works for every database system.

### Why Use docker-compose.yml?

Instead of running long `docker run` commands with many flags:

```bash
# Without docker-compose (tedious, error-prone)
docker run -d --name mysql-db \
  -e MYSQL_ROOT_PASSWORD=secret \
  -e MYSQL_DATABASE=mydb \
  -p 3306:3306 \
  -v mysql-data:/var/lib/mysql \
  --restart unless-stopped \
  mysql:8.0
```

You define everything in a simple `docker-compose.yml` file:

```yaml
# With docker-compose (clean, reusable)
services:
  mysql:
    image: mysql:8.0
    env_file: .env
    ports:
      - "3306:3306"
    volumes:
      - mysql-data:/var/lib/mysql
```

Then just run: `docker compose up -d`

### Key Benefits

1. **Reproducible** - Same setup on any machine
2. **Version controlled** - Commit docker-compose.yml to git
3. **Secure** - Passwords in .env (not in git)
4. **Easy** - One command to start/stop everything
5. **Standard** - Works the same for all databases

### The Three Essential Files

**1. docker-compose.yml** (commit this)

- Defines your database configuration
- Ports, volumes, networks
- Everyone on your team uses this

**2. .env** (DON'T commit this)

- Contains your passwords and secrets
- Specific to your machine
- Add to .gitignore

**3. .env.example** (commit this)

- Template showing what variables are needed
- Team members copy this to .env
- Contains placeholder values like "changeme"

### Quick Start (3 Steps)

```bash
# Step 1: Set up your secrets
cp .env.example .env
nano .env  # Edit passwords

# Step 2: Start the database
docker compose up -d

# Step 3: Verify it's running
docker compose ps
```

Done! Your database is now running and accessible.

---

## Table of Contents

- [How Database Setup Works in Docker](#how-database-setup-works-in-docker)
- [What This Project Does](#what-this-project-does)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Detailed Setup](#detailed-setup)
- [Understanding the Files](#understanding-the-files)
- [Connecting to MySQL](#connecting-to-mysql)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)
- [Advanced Usage](#advanced-usage)

---

## What This Project Does

This project creates a containerized MySQL database with:

- Secure credential management using `.env` files
- Automatic database initialization with sample data
- Persistent data storage (data survives container restarts)
- Health checks for monitoring
- Network isolation for security
- Easy deployment with Docker Compose

---

## Project Structure

```files
mysql/
├── Dockerfile              # Instructions to build the MySQL image
├── docker-compose.yml      # Orchestrates the MySQL container
├── init.sql               # Database initialization script
├── .env                   # Your actual secrets (NOT committed)
├── .env.example           # Template for environment variables (committed)
├── .gitignore             # Prevents committing sensitive files
└── README.md              # This file
```

---

## Prerequisites

- Docker installed and running
- Docker Compose installed
- Basic understanding of MySQL

---

## Quick Start

**1. Set up environment variables:**

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your actual passwords
nano .env  # or use your preferred editor
```

**2. Start the MySQL container:**

```bash
docker compose up -d
```

**3. Verify it's running:**

```bash
docker compose ps
```

**4. Connect to MySQL:**

```bash
docker exec -it mysql-db mysql -u root -p
# Enter the password from your .env file
```

That's it! Your MySQL database is now running.

---

## Detailed Setup

### Step 1: Environment Configuration

The `.env` file contains sensitive information and should NEVER be committed to git.

**Create your `.env` file:**

```bash
cp .env.example .env
```

**Edit the values in `.env`:**

```bash
# .env
MYSQL_ROOT_PASSWORD=your_super_secure_root_password
MYSQL_DATABASE=mydatabase
MYSQL_USER=myuser
MYSQL_PASSWORD=your_secure_user_password
```

**Environment Variables Explained:**

| Variable | Description | Required |
| ---------- | ------------- | ---------- |
| `MYSQL_ROOT_PASSWORD` | Password for the MySQL root user | Yes |
| `MYSQL_DATABASE` | Database name to create on first startup | Yes |
| `MYSQL_USER` | Non-root user to create | Optional |
| `MYSQL_PASSWORD` | Password for the non-root user | Required if MYSQL_USER is set |

### Step 2: Build and Start

**Using Docker Compose (Recommended):**

```bash
# Start in detached mode
docker compose up -d

# View logs
docker compose logs -f

# Check status
docker compose ps
```

**Using Docker directly (Alternative):**

```bash
# Build the image
docker build -t mysql-custom .

# Run the container
docker run -d \
  --name mysql-db \
  -e MYSQL_ROOT_PASSWORD=yourpassword \
  -e MYSQL_DATABASE=mydatabase \
  -e MYSQL_USER=myuser \
  -e MYSQL_PASSWORD=userpassword \
  -p 3307:3306 \
  -v mysql-data:/var/lib/mysql \
  mysql-custom
```

### Step 3: Verify Installation

```bash
# Check if container is running
docker compose ps

# Output should show:
# NAME       COMMAND                  SERVICE   STATUS    PORTS
# mysql_db   "docker-entrypoint.s…"   mysql     running   0.0.0.0:3307->3306/tcp

# Check logs
docker compose logs

# You should see: "ready for connections"
```

---

## Understanding the Files

### Dockerfile

```dockerfile
FROM mysql:8.0
COPY init.sql /docker-entrypoint-initdb.d/
EXPOSE 3306
```

**What it does:**

1. **FROM mysql:8.0** - Uses official MySQL 8.0 image as base
2. **COPY init.sql** - Copies initialization script to special directory
   - Scripts in `/docker-entrypoint-initdb.d/` run automatically on first startup
   - Runs in alphabetical order if multiple files exist
3. **EXPOSE 3306** - Documents that MySQL listens internally on port 3306

### docker-compose.yml

```yaml
version: '3.8'

services:
  mysql:
    build: .                      # Build from Dockerfile in current directory
    container_name: mysql-db      # Name the container
    env_file:
      - .env                      # Load environment variables from .env
    ports:
      - "3307:3306"              # Map host port 3307 to container port 3306
    volumes:
      - mysql-data:/var/lib/mysql # Persist database data
    networks:
      - mysql-network             # Isolated network
    restart: unless-stopped       # Auto-restart on failure
    healthcheck:                  # Monitor container health
      test: ["CMD", "mysqladmin", "ping", "-h", "localhost"]
      interval: 10s
      timeout: 5s
      retries: 5
```

**Key Features:**

1. **env_file** - Loads variables from `.env` for security
2. **volumes** - Persists data even if container is deleted
3. **networks** - Isolates MySQL on its own network
4. **restart** - Ensures MySQL restarts after crashes or reboots
5. **healthcheck** - Docker monitors if MySQL is responding

### init.sql

Runs automatically when the container starts **for the first time**:

```sql
-- Creates tables
CREATE TABLE IF NOT EXISTS users (...)

-- Inserts sample data
INSERT INTO users VALUES (...)
```

**Important Notes:**

- Only runs on **first startup** when database is empty
- If you change init.sql, you must delete the volume:

  ```bash
  docker compose down -v  # Deletes volume
  docker compose up -d    # Recreates with new init.sql
  ```

- You can add multiple `.sql` files - they run in alphabetical order

### .env vs .env.example

**`.env`** (NOT committed):

- Contains your actual secrets
- Used by Docker Compose
- Never commit to git!

**`.env.example`** (committed):

- Template for team members
- Shows what variables are needed
- Uses placeholder values like "changeme"

### .gitignore

```file
.env
*.log
```

Prevents committing sensitive files to git.

---

## Connecting to MySQL

### From Host Machine

**Using MySQL CLI:**

```bash
# If you have MySQL client installed on host
mysql -h 127.0.0.1 -P 3307 -u root -p

# Or using Docker exec
docker exec -it mysql_db mysql -u root -p
```

**Using MySQL Workbench or any GUI:**

- **Host:** `localhost` or `127.0.0.1`
- **Port:** `3307`
- **Username:** `root` or your `MYSQL_USER`
- **Password:** From your `.env` file
- **Database:** Value from `MYSQL_DATABASE`

### From Another Docker Container

**The network is already set up!** When you run `docker compose up -d`, Docker automatically creates the `mysql-network` and your MySQL container is already connected to it.

#### Understanding the Network Setup

Your docker-compose.yml includes:

```yaml
networks:
  mysql-network:
    driver: bridge
```

This means:

- **Network is created automatically** - No manual setup needed
- **MySQL is connected** - Already accessible from other containers
- **DNS is enabled** - Containers can find each other by name

#### Option 1: Add to Same docker-compose.yml (Recommended)

If your application is part of the same project, add it to the same file:

```yaml
services:
  mysql:
    # ... existing mysql config
    networks:
      - mysql-network

  webapp:
    image: myapp
    environment:
      - DB_HOST=mysql          # Use service name, NOT localhost!
      - DB_PORT=3306
      - DB_NAME=mydatabase
      - DB_USER=myuser
      - DB_PASSWORD=mypassword
    networks:
      - mysql-network          # Same network as MySQL
    depends_on:
      - mysql

networks:
  mysql-network:
    driver: bridge
```

Then run:

```bash
docker compose up -d
```

Both containers will be on the same network and can communicate!

#### Option 2: Connect from Separate docker-compose.yml

If your app is in a different project directory:

```yaml
# In your app's docker-compose.yml
services:
  webapp:
    image: myapp
    environment:
      - DB_HOST=mysql
      - DB_PORT=3306
    networks:
      - mysql_mysql-network    # Full network name (project_networkname)

networks:
  mysql_mysql-network:
    external: true             # Use existing network
```

**Important:** The network name includes the project prefix! Check the actual name:

```bash
docker network ls
# Look for: mysql_mysql-network
```

#### Connection Details

From any container on `mysql-network`, connect to MySQL using:

| Setting | Value |
| --------- | ------- |
| **Host** | `mysql` (service name) or `mysql_db` (container name) |
| **Port** | `3306` |
| **Database** | From your `.env` file |
| **Username** | From your `.env` file |
| **Password** | From your `.env` file |

**Connection string format:**

```string
mysql://myuser:mypassword@mysql:3306/mydatabase
```

**Critical Note:** When connecting from another container, use `mysql` or `mysql_db` as the host, **NOT** `localhost` or `127.0.0.1`!

#### Verify Network Connectivity

```bash
# List all networks
docker network ls

# Inspect the mysql network
docker network inspect mysql_mysql-network

# See which containers are connected
docker network inspect mysql_mysql-network | grep Name
```

#### Complete Example: Flask App + MySQL

**Directory structure:**

```file_structure
mysql/
  ├── docker-compose.yml
  └── .env

app/
  ├── docker-compose.yml
  ├── app.py
  └── Dockerfile
```

**mysql/docker-compose.yml** (already exists):

```yaml
services:
  mysql:
    build: .
    container_name: mysql_db
    env_file:
      - .env
    networks:
      - mysql-network

networks:
  mysql-network:
    driver: bridge
```

**app/docker-compose.yml**:

```yaml
services:
  flask-app:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DB_HOST=mysql_db
      - DB_PORT=3306
      - DB_NAME=mydatabase
      - DB_USER=myuser
      - DB_PASSWORD=mypassword
    networks:
      - mysql_mysql-network
    depends_on:
      - mysql

networks:
  mysql_mysql-network:
    external: true
```

**app/app.py**:

```python
import pymysql
import os

# Connect using container name
connection = pymysql.connect(
    host='mysql_db',  # Container name, NOT localhost!
    port=3306,
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    database=os.getenv('DB_NAME')
)

# Use the connection
with connection.cursor() as cursor:
    cursor.execute("SELECT * FROM users")
    print(cursor.fetchall())
```

**Start both:**

```bash
# Start MySQL first
cd mysql/
docker compose up -d

# Start your app
cd ../app/
docker compose up -d
```

Both containers can now communicate!

### Connection Examples

**Python (pymysql):**

```python
import pymysql

connection = pymysql.connect(
    host='localhost',  # or 'mysql' if from another container
    port=3307,
    user='myuser',
    password='mypassword',
    database='mydatabase'
)
```

**Node.js (mysql2):**

```javascript
const mysql = require('mysql2');

const connection = mysql.createConnection({
  host: 'localhost',  // or 'mysql' if from another container
  port: 3307,
  user: 'myuser',
  password: 'mypassword',
  database: 'mydatabase'
});
```

**PHP:**

```php
$conn = new mysqli("localhost", "myuser", "mypassword", "mydatabase");
```

---

## Best Practices

### Security

1. **Never commit `.env` file**
   - Already in `.gitignore`
   - Share `.env.example` instead

2. **Use strong passwords**

   ```bash
   # Generate random password
   openssl rand -base64 32
   ```

3. **Run as non-root when possible**
   - Use `MYSQL_USER` instead of root in your applications

4. **Limit port exposure**

   ```yaml
   ports:
     - "127.0.0.1:3307:3307"  # Only localhost, not 0.0.0.0
   ```

### Data Persistence

**The volume `mysql-data` persists data:**

```bash
# List volumes
docker volume ls

# Inspect volume
docker volume inspect mysql_mysql-data

# Backup volume
docker run --rm \
  -v mysql_mysql-data:/data \
  -v $(pwd):/backup \
  alpine tar czf /backup/mysql-backup.tar.gz -C /data .

# Restore volume
docker run --rm \
  -v mysql_mysql-data:/data \
  -v $(pwd):/backup \
  alpine tar xzf /backup/mysql-backup.tar.gz -C /data
```

### Performance

1. **Allocate enough memory**

   ```yaml
   deploy:
     resources:
       limits:
         memory: 1G
   ```

2. **Monitor resource usage**

   ```bash
   docker stats mysql-db
   ```

---

## Troubleshooting

### Container Won't Start

**Check logs:**

```bash
docker compose logs
```

**Common issues:**

1. **Port 3307 already in use**

   ```bash
   # Find what's using port 3307
   lsof -i :3307
   
   # Kill it or change port in docker-compose.yml
   ports:
     - "3308:3306"
   ```

2. **Missing environment variables**
   - Ensure `.env` file exists
   - Check all required variables are set

3. **Permission errors**

   ```bash
   # Fix volume permissions
   docker compose down
   docker volume rm mysql_mysql-data
   docker compose up -d
   ```

### Can't Connect to MySQL

1. **Container not running**

   ```bash
   docker compose ps
   docker compose up -d
   ```

2. **Wrong credentials**
   - Check `.env` file
   - Verify password doesn't have special characters that need escaping

3. **From another container?**
   - Use service name `mysql`, not `localhost`
   - Ensure both containers on same network

### Init Script Not Running

**Init scripts only run on FIRST startup:**

```bash
# Force re-initialization
docker compose down -v  # Removes volume (DELETES DATA!)
docker compose up -d    # Recreates with fresh database
```

### View Current Data

```bash
# Connect to MySQL
docker exec -it mysql_db mysql -u root -p

# Inside MySQL:
USE mydatabase;
SHOW TABLES;
SELECT * FROM users;
```

---

## Advanced Usage

### Custom MySQL Configuration

**Create `my.cnf`:**

```ini
[mysqld]
max_connections=200
innodb_buffer_pool_size=1G
```

**Mount in docker-compose.yml:**

```yaml
volumes:
  - ./my.cnf:/etc/mysql/conf.d/custom.cnf
```

### Multiple Databases

**In init.sql:**

```sql
CREATE DATABASE IF NOT EXISTS database1;
CREATE DATABASE IF NOT EXISTS database2;

USE database1;
CREATE TABLE ...

USE database2;
CREATE TABLE ...
```

### Connecting Multiple Services

**Full stack example:**

```yaml
version: '3.8'

services:
  mysql:
    build: ./mysql
    env_file:
      - ./mysql/.env
    networks:
      - backend

  api:
    build: ./api
    environment:
      - DB_HOST=mysql
      - DB_PORT=3307
    depends_on:
      - mysql
    networks:
      - backend
      - frontend

  web:
    build: ./web
    ports:
      - "80:80"
    networks:
      - frontend

networks:
  frontend:
  backend:
```

### Backup Automation

**Create `backup.sh`:**

```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
docker exec mysql_db mysqldump -u root -p$MYSQL_ROOT_PASSWORD mydatabase > backup_$DATE.sql
```

**Schedule with cron:**

```bash
# Run daily at 2 AM
0 2 * * * /path/to/backup.sh
```

---

## Useful Commands

```bash
# Start (or rebuild after changes)
docker compose up -d --build

# Stop
docker compose down

# Stop and remove data
docker compose down -v

# Restart
docker compose restart

# View logs
docker compose logs -f

# Execute MySQL commands
docker exec -it mysql_db mysql -u root -p

# Import SQL file
docker exec -i mysql_db mysql -u root -p < myfile.sql

# Export database
docker exec mysql_db mysqldump -u root -p mydatabase > backup.sql

# Check health status
docker inspect mysql_db | grep -A 10 Health
```

---

## Summary

This MySQL setup provides:

- Secure credential management with `.env` files
- Persistent data storage with Docker volumes
- Automatic initialization with custom SQL scripts
- Production-ready configuration with health checks
- Easy deployment with Docker Compose
- Network isolation for security

**Next Steps:**

1. Copy `.env.example` to `.env` and set your passwords
2. Customize `init.sql` for your schema
3. Run `docker compose up -d`
4. Connect your application to `mysql:3307`

Happy coding!
