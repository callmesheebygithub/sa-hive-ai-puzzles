import streamlit as st
import pandas as pd
import mysql.connector
from mysql.connector import errorcode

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
    Topics VARCHAR(255) NOT NULL,
    Puzzle TEXT NOT NULL,
    Title VARCHAR(255),
    Description TEXT,
    Tags VARCHAR(255),
    Links VARCHAR(255),
    Images MEDIUMBLOB
)
""")

print(f"Selected Topic: {topic}")
# --- Streamlit UI ---
st.title("Upload Excel to PuzzleTopics Table")

uploaded_file = st.file_uploader("Choose an Excel file", type=["xlsx", "xls"])

if uploaded_file:
    try:
        # Read Excel file into DataFrame
        df = pd.read_excel(uploaded_file)
        
        # Check if 'Topics' column exists
        if 'Topics' not in df.columns:
            st.error("Excel file must contain a column named 'Topics'")
        else:
            # Insert each topic into the database
            for topic in df['Topics']:
                cursor.execute("INSERT INTO PuzzleTopics (Topics) VALUES (%s)", (topic,))
            conn.commit()
            st.success(f"{len(df)} topics added successfully to PuzzleTopics table!")

    except Exception as e:
        st.error(f"Failed to process file: {e}")

# Close connection when app ends
# (Streamlit usually keeps the session alive, but it's safe to close manually if needed)
# cursor.close()
# conn.close()
