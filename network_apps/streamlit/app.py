import streamlit as st
import pymysql
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="MySQL Data Viewer",
    layout="wide"
)

# Database connection configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'port': int(os.getenv('DB_PORT', '3306')),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME')
}

# Validate required environment variables
required_vars = ['DB_HOST', 'DB_USER', 'DB_PASSWORD', 'DB_NAME']
missing_vars = [var for var in required_vars if not os.getenv(var)]
if missing_vars:
    st.error(f"Missing required environment variables: {', '.join(missing_vars)}")
    st.info("Please create a .env file with these variables. See .env.example for template.")
    st.stop()

@st.cache_resource
def get_db_connection():
    """Create and cache database connection"""
    try:
        connection = pymysql.connect(**DB_CONFIG)
        return connection
    except Exception as e:
        st.error(f"Database connection failed: {str(e)}")
        st.stop()

def fetch_users():
    """Fetch all users from database"""
    conn = get_db_connection()
    try:
        query = "SELECT id, username, email, created_at FROM users ORDER BY id"
        df = pd.read_sql(query, conn)
        return df
    except Exception as e:
        st.error(f"Error fetching users: {str(e)}")
        return pd.DataFrame()

def fetch_posts():
    """Fetch all posts with user information"""
    conn = get_db_connection()
    try:
        query = """
            SELECT 
                p.id,
                p.title,
                p.content,
                u.username,
                p.created_at
            FROM posts p
            JOIN users u ON p.user_id = u.id
            ORDER BY p.id
        """
        df = pd.read_sql(query, conn)
        return df
    except Exception as e:
        st.error(f"Error fetching posts: {str(e)}")
        return pd.DataFrame()

# Main App
st.title("MySQL Data Viewer")
st.markdown("**Simple Streamlit app connected to MySQL via Docker network**")

# Connection status
try:
    conn = get_db_connection()
    st.success(f"Connected to MySQL at `{DB_CONFIG['host']}:{DB_CONFIG['port']}`")
except:
    st.error("Cannot connect to MySQL")
    st.stop()

# Tabs for different views
tab1, tab2 = st.tabs(["Users", "Posts"])
with tab1:
    st.header("Users")
    
    # Fetch and display users
    users_df = fetch_users()
    
    if not users_df.empty:
        st.dataframe(
            users_df,
            use_container_width=True,
            hide_index=True
        )
        st.caption(f"Total users: {len(users_df)}")
    else:
        st.info("No users found in database")

with tab2:
    st.header("Posts")
    
    # Fetch and display posts
    posts_df = fetch_posts()
    
    if not posts_df.empty:
        st.dataframe(
            posts_df,
            use_container_width=True,
            hide_index=True
        )
        st.caption(f"Total posts: {len(posts_df)}")
    else:
        st.info("No posts found in database")

# Footer
st.markdown("---")
st.markdown("""
**How this works:**
- This Streamlit app connects to MySQL via the `mysql_mysql-network` Docker network
- Uses the same database as the FastAPI application
- Reads data in real-time from the MySQL container
- All three containers (MySQL, FastAPI, Streamlit) communicate through Docker networking
""")
