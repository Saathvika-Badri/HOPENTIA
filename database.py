import sqlite3

#  Initialize Database with Correct Schema
def initialize_db():
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        # Corrected schema for locations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE
            )
        """)
        # Safety zones now only contain zone_name (No lat, long, radius)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS safety_zones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                zone_name TEXT UNIQUE
            )
        """)
        conn.commit()

#  Insert a Location
def save_location(location_name):
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO locations (name) VALUES (?)",
                       (location_name.strip(),))
        conn.commit()

#  Get Last Location
def get_last_location():
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM locations ORDER BY id DESC LIMIT 1")
        result = cursor.fetchone()
        return result[0].strip() if result else "No locations stored yet"

#  Get All Locations
def get_all_locations():
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM locations ORDER BY id DESC")
        results = cursor.fetchall()
        return [row[0].strip() for row in results] if results else ["No locations stored yet"]

#  Add Safety Zone (Only Name)
def add_safety_zone(zone_name):
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR IGNORE INTO safety_zones (zone_name) 
            VALUES (?)
        """, (zone_name.strip(),))
        conn.commit()

#  Get All Safety Zones
def get_all_safety_zones():
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT zone_name FROM safety_zones")
        return [row[0].strip() for row in cursor.fetchall()]

#  Check if a Location is a Safety Zone
def is_safety_zone(location_name):
    if not location_name:
        return False  # Avoid errors if location is None or empty
    location_name = location_name.strip().lower()
    safety_zones = [zone.strip().lower() for zone in get_all_safety_zones()]
    
    print(f"[DEBUG] Checking if '{location_name}' is in safety zones: {safety_zones}")
    return location_name in safety_zones  # Case-insensitive check

#  Verify Database Schema
def check_table_schema():
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(locations)")
        print("[DEBUG] locations table schema:", cursor.fetchall())
        cursor.execute("PRAGMA table_info(safety_zones)")
        print("[DEBUG] safety_zones table schema:", cursor.fetchall())

#  Reset Database if Needed
def reset_database():
    with sqlite3.connect("locations.db") as conn:
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS locations")
        cursor.execute("DROP TABLE IF EXISTS safety_zones")
        initialize_db()
        print("Database reset successfully.")

#  Initialize DB & Add Predefined Safety Zones
initialize_db()

predefined_zones = [
    "Home",
    "Mavu Kada",
    "Dwaraka Enclave",
    "Station Road",
    "Shankara Madam",
    "Ragavendrar Kovil"
]

for zone in predefined_zones:
    add_safety_zone(zone)

#  Check Schema and Test Functions
check_table_schema()
print(get_last_location())  # Should return "No locations stored yet"
print(get_all_safety_zones())  # Should return the predefined safety zones
