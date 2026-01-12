#!/bin/bash

# Configuration
export DATABASE_URL="mysql+pymysql://deepon:Pass123@localhost:3306/library_db"

echo "------------------------------------------------"
echo "Starting Database Wipe and Fresh Setup..."
echo "------------------------------------------------"

# 1. Sync Dependencies
echo "[1/4] Syncing environment..."
uv sync

# 2. Reset Database (Drop and Recreate)
echo -e "\n[2/4] Dropping and Recreating Database..."
uv run reset

# 3. Apply Migrations
echo -e "\n[3/4] Running Migrations..."
uv run migrate

# 4. Seed Data
echo -e "\n[4/4] Seeding Fake Data..."
uv run seed

echo -e "\n------------------------------------------------"
echo "SUCCESS: Database 'library_db' has been reset and seeded."
echo "User: deepon | Password: Pass123"
echo "------------------------------------------------"
