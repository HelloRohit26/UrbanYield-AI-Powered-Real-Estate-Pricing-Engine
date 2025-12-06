import pandas as pd
from sqlalchemy import create_engine
import ast # Library to safely evaluate strings like lists

# --- CONFIGURATION ---
DB_USER = "postgres"
DB_PASS = "rohit" # <--- UPDATE THIS
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "urbanyield_db"

def clean_price(price_str):
    """Converts '$1,200.00' string to 1200.0 float"""
    if pd.isna(price_str):
        return None
    clean_str = price_str.replace('$', '').replace(',', '')
    return float(clean_str)

def count_amenities(amenities_str):
    """Converts '["Wifi", "AC"]' string to count: 2"""
    try:
        # The data comes as a string that LOOKS like a list.
        # ast.literal_eval turns it into a real python list.
        amenities_list = ast.literal_eval(amenities_str)
        return len(amenities_list)
    except:
        return 0

def run_pipeline():
    print("🧹 Starting Data Cleaning Pipeline...")
    
    # 1. Connect to DB
    connection_string = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(connection_string)
    
    # 2. Extract Raw Data
    print("📥 Fetching raw data from SQL...")
    df = pd.read_sql("SELECT * FROM raw_listings", engine)
    print(f"   Rows fetched: {len(df)}")
    
    # 3. Data Cleaning & Transformation
    print("⚙️  Transforming data...")
    
    # Fix Price (Text -> Number)
    df['price_cleaned'] = df['price'].apply(clean_price)
    
    # Fix Amenities (List String -> Count Number)
    df['amenity_count'] = df['amenities'].apply(count_amenities)
    
    # Fill Missing Values
    # If bedrooms/beds are missing, assume 1 (common logic for studios)
    df['bedrooms'] = df['bedrooms'].fillna(1)
    df['beds'] = df['beds'].fillna(1)
    df['review_scores_rating'] = df['review_scores_rating'].fillna(df['review_scores_rating'].mean())
    
    # 4. Feature Engineering (Creating New Info)
    # Create 'is_luxury': True if price > $300
    df['is_luxury'] = df['price_cleaned'] > 300
    
    # Select only columns needed for ML
    ml_df = df[[
        'id', 'price_cleaned', 'bedrooms', 'beds', 'accommodates', 
        'amenity_count', 'number_of_reviews', 'review_scores_rating', 
        'latitude', 'longitude', 'room_type'
    ]].copy()
    
    # Rename price column for clarity
    ml_df.rename(columns={'price_cleaned': 'price'}, inplace=True)
    
    # 5. Load to 'Processed' Table
    print("📤 Saving cleaned data to 'processed_listings' table...")
    ml_df.to_sql('processed_listings', engine, if_exists='replace', index=False)
    
    print("🎉 Success! Data is cleaned and ready for AI.")

if __name__ == "__main__":
    run_pipeline()