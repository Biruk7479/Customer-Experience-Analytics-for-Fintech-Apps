import pandas as pd
import psycopg2
from psycopg2 import sql
import os
import sys

def get_db_connection():
    """
    Attempts to connect to a local PostgreSQL database.
    Adjust credentials as needed.
    """
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="postgres", # Default database
            user="postgres",     # Default user
            password="password"  # Common default, might need change
        )
        return conn
    except Exception as e:
        print(f"Warning: Could not connect to PostgreSQL: {e}")
        print("Generating SQL files instead...")
        return None

def create_schema(conn=None):
    schema_sql = """
    DROP TABLE IF EXISTS reviews CASCADE;
    DROP TABLE IF EXISTS sentiment_logs CASCADE;
    
    CREATE TABLE reviews (
        id SERIAL PRIMARY KEY,
        bank_name VARCHAR(50),
        review_text TEXT,
        review_date TIMESTAMP,
        rating INT,
        thumbs_up INT,
        source VARCHAR(20) DEFAULT 'Google Play'
    );
    
    CREATE TABLE sentiment_logs (
        id SERIAL PRIMARY KEY,
        review_id INT REFERENCES reviews(id),
        sentiment_label VARCHAR(20),
        sentiment_score FLOAT,
        keywords TEXT
    );
    """
    
    if conn:
        try:
            cur = conn.cursor()
            cur.execute(schema_sql)
            conn.commit()
            cur.close()
            print("✓ Schema created in database.")
        except Exception as e:
            print(f"Error creating schema: {e}")
    
    # Always save to file for documentation
    with open('schema.sql', 'w') as f:
        f.write(schema_sql)
    print("✓ Schema saved to schema.sql")

def insert_data(conn=None):
    try:
        df = pd.read_csv('../data/sentiment_analysis.csv')
        print(f"Loading {len(df)} rows to database...")
        
        insert_sql_lines = []
        
        if conn:
            cur = conn.cursor()
            
        for _, row in df.iterrows():
            # Escape single quotes for SQL
            review_text = str(row['review']).replace("'", "''")
            bank_name = row['bank']
            date = row['date']
            sentiment = row['sentiment_label']
            conf = row['sentiment_score']
            
            # Insert into reviews
            sql_review = f"""
            INSERT INTO reviews (bank_name, review_text, review_date, rating)
            VALUES ('{bank_name}', '{review_text}', '{date}', 0) 
            RETURNING id;
            """
            
            if conn:
                cur.execute(sql_review)
                review_id = cur.fetchone()[0]
                
                # Insert into sentiment_logs
                sql_sent = f"""
                INSERT INTO sentiment_logs (review_id, sentiment_label, sentiment_score)
                VALUES ({review_id}, '{sentiment}', {conf});
                """
                cur.execute(sql_sent)
            
            # For file dump (simplified)
            insert_sql_lines.append(f"-- Review for {bank_name}")
            insert_sql_lines.append(f"INSERT INTO reviews (bank_name, review_text, review_date) VALUES ('{bank_name}', '{review_text[:50]}...', '{date}');")

        if conn:
            conn.commit()
            cur.close()
            print("✓ Data inserted into PostgreSQL.")
            
        with open('data_dump.sql', 'w') as f:
            f.write("\n".join(insert_sql_lines[:50])) # Save first 50 for preview
        print("✓ Sample data insert SQL saved to data_dump.sql")
            
    except Exception as e:
        print(f"Error inserting data: {e}")

if __name__ == "__main__":
    print("Starting Database Setup (Task 3)...")
    
    # Try to connect
    conn = get_db_connection()
    
    # Create Tables
    create_schema(conn)
    
    # Insert Data
    insert_data(conn)
    
    if conn:
        conn.close()
    
    print("Database setup complete.")