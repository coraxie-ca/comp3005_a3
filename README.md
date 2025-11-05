# COMP 3005 A3 Q1

Video Demonstration
- [Watch the demo video](https://youtu.be/Qz3aRxI09yQ)

Prerequisites
- Python 3
- PostgreSQL server installed and running

Install Python dependencies
```bash
pip install psycopg[binary] tabulate
```

Create the database
- Using psql (adjust port and user if needed):
  ```bash
  psql -h localhost -p 5433 -U postgres -c "CREATE DATABASE a3;"
  ```
- To create the `students` table and insert initial data, run the included `database.sql` script:
  ```bash
  psql -h localhost -p 5433 -U postgres -d a3 -f database.sql
  ```
- Or use pgAdmin or Postgres.app GUI to create the database and run the SQL script.

Connection notes
- Example connection used in the code:
  psycopg.connect(host="localhost", port=5433, dbname="a3", user="postgres", password="<password>")
- Default Postgres port is 5432; some installs use 5433 — match the port to your server.

Run the script
```bash
python crud.py
```
