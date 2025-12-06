import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import xgboost as xgb
import joblib  # Used to save the "brain" to a file
import os

# --- CONFIGURATION ---
DB_USER = "postgres"
DB_PASS = "rohit"  # <--- UPDATE THIS
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "urbanyield_db"
MODEL_PATH = "src/models/price_predictor.pkl"

def train():
    print("🧠 Starting Model Training...")

    # 1. Load Cleaned Data
    connection_string = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(connection_string)
    
    print("📥 Loading data from 'processed_listings'...")
    df = pd.read_sql("SELECT * FROM processed_listings", engine)

    # 2. Prepare Data for AI
    # We need to convert text categories (like "Entire home") into numbers
    # This is called "One-Hot Encoding"
    df_encoded = pd.get_dummies(df, columns=['room_type'], drop_first=True)
    
    # Define features (X) and target (y)
    # We drop 'id', 'price', etc. from inputs
    X = df_encoded.drop(columns=['id', 'price', 'latitude', 'longitude']) 
    y = df_encoded['price']

    # Split: 80% for training, 20% for testing
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 3. Train the Model (XGBoost)
    print("🏋️  Training XGBoost Model (this might take a few seconds)...")
    model = xgb.XGBRegressor(
        objective='reg:squarederror',
        n_estimators=100, 
        learning_rate=0.1,
        max_depth=5
    )
    model.fit(X_train, y_train)

    # 4. Evaluate
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    
    print(f"✅ Model Trained!")
    print(f"   - Mean Absolute Error: ${mae:.2f} (On average, we are off by this much)")
    print(f"   - Accuracy Score (R2): {r2:.2f}")

    # 5. Save the Model
    # We save it so the website can use it later without re-training
    joblib.dump(model, MODEL_PATH)
    # Also save the column names so we know what order to feed data later
    joblib.dump(list(X.columns), "src/models/model_columns.pkl")
    
    print(f"💾 Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    train()