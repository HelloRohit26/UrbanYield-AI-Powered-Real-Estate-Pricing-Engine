import pandas as pd
from sqlalchemy import create_engine
import os
import os
from dotenv import load_dotenv
# --- CONFIGURATION ---
LOCAL_PATH = r"data/raw/listings.csv.gz"  # Reading the file you downloaded manually


load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")


def ingest_data():
    print("🚀 Starting Database Load Process...")
    
    # 1. Check if file exists
    if not os.path.exists(LOCAL_PATH):
        print(f"❌ Error: File not found at {LOCAL_PATH}")
        print("Please download it manually and place it in the 'data/raw' folder.")
        return

    # 2. Load Data from Local File
    cols_to_keep = [
        'id', 'listing_url', 'name', 'description', 'neighborhood_overview',
        'host_id', 'host_since', 'neighbourhood_cleansed', 'latitude', 'longitude',
        'property_type', 'room_type', 'accommodates', 'bathrooms_text', 'bedrooms',
        'beds', 'amenities', 'price', 'number_of_reviews', 'review_scores_rating',
        'instant_bookable'
    ]
    
    try:
        print("📖 Reading CSV into Pandas (this may take a moment)...")
        # Pandas can read .gz files directly
        df = pd.read_csv(LOCAL_PATH, usecols=cols_to_keep, compression='gzip')
        print(f"✅ Data Loaded into DataFrame. Shape: {df.shape}")
        
        # 3. Basic cleaning
        # Remove the '$' and ',' from price so it can be a number later
        # We do this quickly here to ensure the load doesn't crash if types are weird
        df = df.dropna(subset=['price'])
        
        # 4. Connect to Database
        connection_string = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        engine = create_engine(connection_string)
        
        # 5. Load to SQL
        print("⏳ Loading data into PostgreSQL...")
        df.to_sql('raw_listings', engine, if_exists='replace', index=False)
        print("🎉 Success! Data is now in the 'raw_listings' table.")
        
    except Exception as e:
        print(f"❌ Error during processing: {e}")

if __name__ == "__main__":
    ingest_data()