import sqlite3

from src.ingestion.scraper import get_fake_houses

# Create/path of the DataBase

DB_PATH = "database/houses.db"

# ----------------------------------------------------
# Connect to the DB
# Returns 'Connection' object (conn), represents the open connection with the DB
# ----------------------------------------------------

def create_connection():
    
    conn = sqlite3.connect(DB_PATH)
    
    return conn

# ----------------------------------------------------
# Create a table in the DB
# conn -> open conection with the DB
# ----------------------------------------------------

def create_table(conn):
    
    # Create cursor, which is used to execute SQL commands

    cursor = conn.cursor()
    
    # Execute the SQL command
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS houses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        price INTEGER,
        vmc INTEGER,
        area_m2 INTEGER,
        rooms INTEGER,
        neighborhood TEXT,
        url TEXT
        )
    
    """)    
    
    # Catch error in case the column already exists
    try:
        cursor.execute("""
            ALTER TABLE houses
            ADD COLUMN bathrooms INTEGER
        """)
        
    # Doesn't fail if the column already exists
    except sqlite3.OperationalError:
        print("This column already exists or an error happened")
        
    
    # Commits the pending modifications in the DB
    
    conn.commit()
    
# ----------------------------------------------------
# Insert a new row in the DB
# conn -> open conection with the DB
# house -> dict with the data to insert in the DB
# ----------------------------------------------------

def insert_house(conn, house):
    
    cursor = conn.cursor()
    
    # Execute the SQL command with ? placeholders
    # Placeholders are used for error control and security reasons
    # SQL Injection
    
    cursor.execute("""
    INSERT INTO houses (title, price, vmc, area_m2, rooms, bathrooms, neighborhood, url)
    VALUES (?,?,?,?,?,?,?,?)
    """, (
        house["title"],
        house["price"],
        house["vmc"],
        house["area_m2"],
        house["rooms"],
        house["bathrooms"],
        house["neighborhood"],
        house["url"]
    ))
    
    conn.commit()
    
# ----------------------------------------------------
# Get all stored houses from the DB
# ---------------------------------------------------

def get_all_houses(conn):
    
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM houses")
    
    # fetchall() returns the result of the query as a list of tuple
    
    return cursor.fetchall()

def get_house_by_id(conn, id):
    
    cursor = conn.cursor()
    
    # Use ? for the id parameter to prevent SQL injection
    
    cursor.execute("SELECT * FROM houses WHERE id = ?", (id,))
    
    return cursor.fetchone()



# --------------------------------------------------
# This block is the main function of the script
# Will only be executed if the script is run directly
# If we import this script as a module it won't be executed
# --------------------------------------------------

if __name__ == "__main__":
    
    conn = create_connection()
    
    create_table(conn)
    
    # Call to the scraper function

    house_list = get_fake_houses()
    
    for house in house_list:
        insert_house(conn, house)
    
    houses = get_all_houses(conn)
    
    for h in houses:
        print(h)
        
    # Close the connection to the database
    # Always close it for release of resources
    
    conn.close()