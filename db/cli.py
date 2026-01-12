import subprocess
import sys
import os
from sqlalchemy import create_engine, text
from sqlalchemy.engine.url import make_url

def get_admin_connection_url():
    """
    Constructs an admin connection URL from environment variables.
    Defaults to root with no password on localhost.
    """
    admin_user = os.getenv("DB_ADMIN_USER", "root")
    admin_pass = os.getenv("DB_ADMIN_PASSWORD", os.getenv("MYSQL_ROOT_PASSWORD", ""))
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    
    return f"mysql+pymysql://{admin_user}:{admin_pass}@{host}:{port}"

def bootstrap():
    """
    Bootstraps the database:
    1. Connects as Admin (root).
    2. Creates the target database.
    3. Creates the target user and grants privileges.
    """
    target_url_str = os.getenv("DATABASE_URL")
    if not target_url_str:
        print("Error: DATABASE_URL is not set.")
        sys.exit(1)

    try:
        target_url = make_url(target_url_str)
        target_db = target_url.database
        target_user = target_url.username
        target_pass = target_url.password
        target_host = target_url.host

        print(f"Bootstrapping environment for database '{target_db}'...")
        
        admin_url = get_admin_connection_url()
        engine = create_engine(admin_url, isolation_level="AUTOCOMMIT")
        
        with engine.connect() as conn:
            print(f"Creating database '{target_db}'...")
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {target_db} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
            
            if target_user and target_pass:
                print(f"Creating/Updating user '{target_user}'@'{target_host}'...")
                conn.execute(text(f"CREATE USER IF NOT EXISTS '{target_user}'@'{target_host}' IDENTIFIED BY '{target_pass}'"))
                conn.execute(text(f"ALTER USER '{target_user}'@'{target_host}' IDENTIFIED BY '{target_pass}'"))
                print(f"Granting privileges on '{target_db}' to '{target_user}'...")
                conn.execute(text(f"GRANT ALL PRIVILEGES ON {target_db}.* TO '{target_user}'@'{target_host}'"))
                conn.execute(text("FLUSH PRIVILEGES"))
            
            print("Bootstrap completed successfully.")
            
    except Exception as e:
        print(f"\nBootstrap failed: {e}")
        sys.exit(1)

def reset_db():
    """
    Drops and recreates the target database using target user credentials.
    Then triggers migration and seeding.
    """
    target_url_str = os.getenv("DATABASE_URL")
    if not target_url_str:
        print("Error: DATABASE_URL is not set.")
        sys.exit(1)

    try:
        url = make_url(target_url_str)
        target_db = url.database
        server_url = url.set(database="")
        
        print(f"Connecting to MySQL as {url.username} to reset database '{target_db}'...")
        engine = create_engine(server_url, isolation_level="AUTOCOMMIT")
        
        with engine.connect() as conn:
            print(f"Dropping database '{target_db}' if exists...")
            conn.execute(text(f"DROP DATABASE IF EXISTS {target_db}"))
            print(f"Creating database '{target_db}'...")
            conn.execute(text(f"CREATE DATABASE {target_db} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
            print("Database reset successfully.")

    except Exception as e:
        print(f"Error resetting database: {e}")
        sys.exit(1)

def ensure_database_exists():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        print("Error: DATABASE_URL is not set.")
        sys.exit(1)

    try:
        url = make_url(database_url)
        target_db = url.database
        server_url = url.set(database="")
        engine = create_engine(server_url, isolation_level="AUTOCOMMIT")
        with engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {target_db} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
            
    except Exception as e:
        print(f"Warning: Could not auto-create database: {e}")

def migrate():
    ensure_database_exists()
    try:
        cmd = ["alembic", "upgrade", "head"]
        subprocess.check_call(cmd)
        print("Migrations applied successfully.")
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)
    except FileNotFoundError:
        sys.exit(1)
