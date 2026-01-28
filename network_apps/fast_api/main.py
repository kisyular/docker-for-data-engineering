from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
import pymysql
from typing import List, Optional
from datetime import datetime
import os

app = FastAPI(
    title="MySQL API",
    description="API to interact with MySQL database - View and Insert data",
    version="1.0.0"
)

# Database connection configuration
# No defaults - application will fail if .env is not configured
# This is safer than having hardcoded credentials as fallbacks
DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'port': int(os.getenv('DB_PORT', '3306')),  # Port can have default
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME')
}

# Validate required environment variables on startup
required_vars = ['DB_HOST', 'DB_USER', 'DB_PASSWORD', 'DB_NAME']
missing_vars = [var for var in required_vars if not os.getenv(var)]
if missing_vars:
    raise RuntimeError(
        f"Missing required environment variables: {', '.join(missing_vars)}\n"
        f"Please create a .env file with these variables. See .env.example for template."
    )

def get_db_connection():
    """Create and return a database connection"""
    try:
        connection = pymysql.connect(**DB_CONFIG)
        return connection
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

# Pydantic models for request/response
class User(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: Optional[int] = None
    username: str
    email: str
    created_at: Optional[datetime] = None

class UserCreate(BaseModel):
    username: str
    email: str

class Post(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: Optional[int] = None
    user_id: int
    title: str
    content: str
    created_at: Optional[datetime] = None

class PostCreate(BaseModel):
    user_id: int
    title: str
    content: str

# Root endpoint
@app.get("/")
def read_root():
    """API Home - Check if the service is running"""
    return {
        "message": "MySQL API is running",
        "docs": "/docs",
        "redoc": "/redoc"
    }

# Health check
@app.get("/health")
def health_check():
    """Check database connectivity"""
    try:
        conn = get_db_connection()
        conn.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database unhealthy: {str(e)}")

# User endpoints
@app.get("/users", response_model=List[User])
def get_users():
    """Get all users from the database"""
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()
        return users
    finally:
        conn.close()

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    """Get a specific user by ID"""
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            user = cursor.fetchone()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
        return user
    finally:
        conn.close()

@app.post("/users", response_model=User, status_code=201)
def create_user(user: UserCreate):
    """Create a new user"""
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute(
                "INSERT INTO users (username, email) VALUES (%s, %s)",
                (user.username, user.email)
            )
            conn.commit()
            user_id = cursor.lastrowid
            
            # Fetch the created user
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            created_user = cursor.fetchone()
        return created_user
    finally:
        conn.close()

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    """Delete a user by ID"""
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
            conn.commit()
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="User not found")
        return {"message": f"User {user_id} deleted successfully"}
    finally:
        conn.close()

# Post endpoints
@app.get("/posts", response_model=List[Post])
def get_posts():
    """Get all posts from the database"""
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM posts")
            posts = cursor.fetchall()
        return posts
    finally:
        conn.close()

@app.get("/posts/{post_id}", response_model=Post)
def get_post(post_id: int):
    """Get a specific post by ID"""
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
            post = cursor.fetchone()
            if not post:
                raise HTTPException(status_code=404, detail="Post not found")
        return post
    finally:
        conn.close()

@app.get("/users/{user_id}/posts", response_model=List[Post])
def get_user_posts(user_id: int):
    """Get all posts by a specific user"""
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM posts WHERE user_id = %s", (user_id,))
            posts = cursor.fetchall()
        return posts
    finally:
        conn.close()

@app.post("/posts", response_model=Post, status_code=201)
def create_post(post: PostCreate):
    """Create a new post"""
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            # Check if user exists
            cursor.execute("SELECT id FROM users WHERE id = %s", (post.user_id,))
            if not cursor.fetchone():
                raise HTTPException(status_code=404, detail="User not found")
            
            # Create post
            cursor.execute(
                "INSERT INTO posts (user_id, title, content) VALUES (%s, %s, %s)",
                (post.user_id, post.title, post.content)
            )
            conn.commit()
            post_id = cursor.lastrowid
            
            # Fetch the created post
            cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
            created_post = cursor.fetchone()
        return created_post
    finally:
        conn.close()

@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    """Delete a post by ID"""
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))
            conn.commit()
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Post not found")
        return {"message": f"Post {post_id} deleted successfully"}
    finally:
        conn.close()
