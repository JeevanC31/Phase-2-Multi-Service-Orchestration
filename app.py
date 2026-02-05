from flask import Flask, render_template
from datetime import datetime
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD")
    )

# Initialize table (runs once when app starts)
def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS page_visits (
            id SERIAL PRIMARY KEY,
            count INTEGER
        );
    """)
    cur.execute("""
        INSERT INTO page_visits (count)
        SELECT 0
        WHERE NOT EXISTS (SELECT 1 FROM page_visits);
    """)
    conn.commit()
    cur.close()
    conn.close()

init_db()

@app.route("/")
def home():
    now = datetime.now()
    return render_template(
        "index.html",
        date=now.strftime("%d %B %Y"),
        day=now.strftime("%A")
    )

@app.route("/about")
def about():
    conn = get_db_connection()
    cur = conn.cursor()

    # Increase visitor count
    cur.execute("UPDATE page_visits SET count = count + 1 RETURNING count;")
    visits = cur.fetchone()[0]

    # Get DB version
    cur.execute("SELECT version();")
    version = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return render_template(
        "about.html",
        visits=visits,
        db_version=version
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
