import os
import requests
import sqlite3
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FOURSQUARE_API_KEY")

if not API_KEY:
    print("❌ Missing API key in .env")
    exit()

conn = sqlite3.connect("data/reviews.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT,
    name TEXT,
    rating TEXT,
    text TEXT,
    date TEXT
)
""")

LOCATION = input("Enter place name: ")

headers = {"Authorization": API_KEY}

print("Searching...")

res = requests.get(
    "https://api.foursquare.com/v3/places/search",
    headers=headers,
    params={"query": LOCATION, "limit": 1}
).json()

results = res.get("results", [])

if not results:
    print("No results found")
    exit()

place_id = results[0]["fsq_id"]

print("Fetching reviews...")

tips = requests.get(
    f"https://api.foursquare.com/v3/places/{place_id}/tips",
    headers=headers
).json().get("results", [])

for t in tips:
    c.execute("""
        INSERT INTO reviews (location, name, rating, text, date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        LOCATION,
        "Foursquare User",
        "",
        t.get("text", ""),
        t.get("created_at", "")
    ))

conn.commit()
conn.close()

print("DONE → DB updated")