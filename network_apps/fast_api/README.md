# FastAPI MySQL Application

A REST API built with FastAPI that connects to the MySQL Docker container. Features automatic Swagger UI documentation for easy testing and interaction.

---

## Features

- **Automatic Swagger UI** at `/docs` - Interactive API documentation
- **ReDoc** at `/redoc` - Alternative API documentation
- **CRUD Operations** for Users and Posts
- **Connects to MySQL** container via Docker network
- **Health Check** endpoint for monitoring
- **Hot Reload** enabled for development

---

## Quick Start

**1. Make sure MySQL is running:**

```bash
cd ../mysql
docker compose up -d
```

**2. Set up environment variables:**

```bash
cd ../fast_api
cp .env.example .env
nano .env  # Edit with your MySQL credentials
```

**3. Start the FastAPI application:**

```bash
docker compose up -d --build
```

**3. Access Swagger UI:**

Open your browser and go to:

- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **API Root:** [http://localhost:8000](http://localhost:8000)

---

## Security: Environment Variables

This project uses the same secure credential pattern as the MySQL setup:

**Files:**

- `.env` - Your actual credentials (NOT committed, in .gitignore)
- `.env.example` - Template showing required variables (committed to git)
- `docker-compose.yml` - Uses `env_file: .env` (committed to git)

**Setup:**

```bash
cp .env.example .env
nano .env  # Edit your credentials
```

**Important:** The `.env` file contains your database password and should NEVER be committed to git.

---

## API Endpoints

### Health & Info

| Method | Endpoint  | Description                 |
|--------|-----------|-----------------------------|
| GET    | `/`       | API information             |
| GET    | `/health` | Database connectivity check |

### Users

| Method | Endpoint            | Description              |
|--------|---------------------|--------------------------|
| GET    | `/users`            | Get all users            |
| GET    | `/users/{user_id}`  | Get user by ID           |
| POST   | `/users`            | Create new user          |
| DELETE | `/users/{user_id}`  | Delete user              |

### Posts

| Method | Endpoint                  | Description                 |
|--------|---------------------------|-----------------------------|
| GET    | `/posts`                  | Get all posts               |
| GET    | `/posts/{post_id}`        | Get post by ID              |
| GET    | `/users/{user_id}/posts`  | Get all posts by user       |
| POST   | `/posts`                  | Create new post             |
| DELETE | `/posts/{post_id}`        | Delete post                 |

---

## Using Swagger UI

### View Data

1. Go to [http://localhost:8000/docs](http://localhost:8000/docs)
2. Expand `GET /users` endpoint
3. Click **"Try it out"**
4. Click **"Execute"**
5. See the response with all users

### Insert Data

**Create a new user:**

1. Expand `POST /users`
2. Click **"Try it out"**
3. Edit the JSON:

   ```json
   {
     "username": "newuser",
     "email": "newuser@example.com"
   }
   ```

4. Click **"Execute"**
5. See the created user in the response

**Create a new post:**

1. Expand `POST /posts`
2. Click **"Try it out"**
3. Edit the JSON:

   ```json
   {
     "user_id": 1,
     "title": "My First Post",
     "content": "This is the content of my post"
   }
   ```

4. Click **"Execute"**

---

## Environment Variables

All sensitive configuration is stored in `.env` file (not committed):

| Variable      | Example         | Description           |
| ------------- | ----------------|-----------------------|
| `DB_HOST`     | `mysql-db`      | MySQL container name  |
| `DB_PORT`     | `3306`          | Internal MySQL port   |
| `DB_USER`     | `myuser`        | MySQL username        |
| `DB_PASSWORD` | `mypassword456` | MySQL password        |
| `DB_NAME`     | `mydatabase`    | Database name         |

**Must match the values from your MySQL `.env` file!**

---

## Testing the API

### Using curl

**Get all users:**

```bash
curl http://localhost:8000/users
```

**Create a user:**

```bash
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com"}'
```

**Get user by ID:**

```bash
curl http://localhost:8000/users/1
```

**Create a post:**

```bash
curl -X POST http://localhost:8000/posts \
  -H "Content-Type: application/json" \
  -d '{"user_id":1,"title":"Test Post","content":"This is a test"}'
```

### Using Python

```python
import requests

# Get all users
response = requests.get("http://localhost:8000/users")
print(response.json())

# Create a user
new_user = {
    "username": "pythonuser",
    "email": "python@example.com"
}
response = requests.post("http://localhost:8000/users", json=new_user)
print(response.json())
```

---

## How It Works

### Connection to MySQL

The FastAPI app connects to MySQL using the Docker network `mysql_mysql-network`:

```yaml
networks:
  mysql_mysql-network:
    external: true  # Uses the network created by MySQL container
```

**Key points:**

- Uses container name `mysql-db` as hostname
- Connects on internal port `3306` (not 3307!)
- Both containers must be on the same network
- No need to expose MySQL to host for this to work

### Automatic Documentation

FastAPI automatically generates:

- **OpenAPI schema** - Standard API specification
- **Swagger UI** - Interactive testing interface
- **ReDoc** - Clean documentation interface

All endpoints, request models, and responses are documented automatically based on:

- Python type hints
- Pydantic models
- Function docstrings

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

**3. Run the server:**

```bash
uvicorn main:app --reload
```

Access at [http://localhost:8000/docs](http://localhost:8000/docs)

### View logs

```bash
# View live logs
docker compose logs -f

# View only FastAPI logs
docker logs -f fastapi-app
```

### Rebuild after changes

```bash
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

**Check FastAPI logs:**

```bash
docker logs fastapi-app
```

### Port 8000 already in use

**Change the port in docker-compose.yml:**

```yaml
ports:
  - "8001:8000"  # Use 8001 on host
```

Then access at [http://localhost:8001/docs](http://localhost:8001/docs)

### Changes not reflecting

```bash
# Rebuild and restart
docker compose down
docker compose up -d --build
```

---

## Project Structure

```file_structure
fast_api/
├── main.py              # FastAPI application with all endpoints
├── requirements.txt     # Python dependencies
├── Dockerfile          # Container build instructions
├── docker-compose.yml  # Service orchestration (no secrets!)
├── .env                # Your actual credentials (NOT committed)
├── .env.example        # Template for environment variables (committed)
├── .gitignore         # Ignores .env, Python cache
└── README.md          # This file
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

# Execute Python in container
docker exec -it fastapi-app python

# Shell access
docker exec -it fastapi-app /bin/bash
```

---

## Next Steps

- Add authentication (JWT tokens)
- Add input validation and error handling
- Implement pagination for list endpoints
- Add filtering and sorting
- Create database migrations
- Add unit tests
- Set up CI/CD pipeline

---

## Summary

This FastAPI application provides:

- **Interactive API documentation** with Swagger UI
- **Full CRUD operations** for users and posts
- **Seamless MySQL integration** via Docker networks
- **Development-friendly** with hot reload
- **Production-ready** with health checks and error handling

Access Swagger UI at [http://localhost:8000/docs](http://localhost:8000/docs) to start testing!
