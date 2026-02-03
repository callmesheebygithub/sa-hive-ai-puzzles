import streamlit as st
import pandas as pd
import mysql.connector
from mysql.connector import errorcode
from Puzzle_Generations import generate_puzzle_content
# Database connection config
config = {
    'user': 'root',     
    'password': 'Admin@123',  
    'host': 'localhost',          
}

# Connect to MySQL
try:
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
except mysql.connector.Error as err:
    st.error(f"Error: {err}")
    st.stop()

# Create database and tables if not exist
cursor.execute("CREATE DATABASE IF NOT EXISTS SocialMedia")
cursor.execute("USE SocialMedia")

cursor.execute("""
CREATE TABLE IF NOT EXISTS PuzzleTopics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Topics VARCHAR(255) NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Contents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Topics TEXT ,
    Puzzle TEXT,
    Title TEXT,
    Description TEXT,
    Explaination TEXT,
    Tags TEXT,
    Links TEXT,
    Images MEDIUMBLOB
);

""")
# Select the database
cursor.execute("USE SocialMedia")

# Query to get the first row from PuzzleTopics
cursor.execute("SELECT Topics FROM PuzzleTopics LIMIT 1")

# Fetch the first row
row = cursor.fetchone()  # fetchone() gets a single row

if not row:
    print("No data found in PuzzleTopics table.")
    exit(1)

topic = row[0]
Puzzle, Title, Description, Tags, Explanation_Answer = generate_puzzle_content(topic)

# print("\n--- Generated Puzzle Content ---\n")
# print("Puzzle:\n", Puzzle)
# print("\nTitle:\n", Title)
# print("\nDescription:\n", Description)
# print("\nTags:\n", Tags)
# print("\nExplanation/Answer:\n", Explanation_Answer)

# ==========================
# FUNCTION TO SAVE CONTENT
# ==========================
def save_content(topic, puzzle, title, description, tags, Explaination):
    insert_query = """
    INSERT INTO Contents (Topics, Puzzle, Title, Description, Explaination, Tags, Links, Images)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.execute(insert_query, (
        topic,
        puzzle,
        title,
        description,
        Explaination,
        tags,
        None,   # Links (empty for now)
        None    # Images (empty for now)
    ))

    conn.commit()
save_content(topic, Puzzle, Title, Description, Tags, Explanation_Answer)