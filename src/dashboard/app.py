import streamlit as st
import pandas as pd
import joblib
import xgboost as xgb
import datetime  # <--- NEW IMPORT
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv 

# Load the secrets from the .env file
load_dotenv() 

# --- CONFIGURATION ---
# Now we fetch the key securely
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") 

if not GOOGLE_API_KEY:
    raise ValueError("API Key not found! check your .env file.")


# Load the saved Model and Column names
MODEL_PATH = "src/models/price_predictor.pkl"
COLUMNS_PATH = "src/models/model_columns.pkl"

@st.cache_resource
def load_artifacts():
    """Load the model and column list only once to save speed"""
    model = joblib.load(MODEL_PATH)
    model_columns = joblib.load(COLUMNS_PATH)
    return model, model_columns

# --- NEW FUNCTION: SIMULATE EVENTS ---
def get_event_factor():
    """
    Checks if today is a weekend or holiday season to adjust price.
    In a real app, this would call an API like PredictHQ.
    """
    today = datetime.date.today()
    
    # 1. Check if it is a Weekend (Friday/Saturday)
    # Weekday: 4=Friday, 5=Saturday, 6=Sunday
    is_weekend = today.weekday() >= 4 
    
    # 2. Simulated "Holiday Season" (e.g., December)
    is_holiday_season = (today.month == 12)
    
    multiplier = 1.0
    message = "Standard Market Demand"
    
    if is_holiday_season:
        multiplier = 1.50 # +50% price
        message = "🔥 High Demand: Holiday Season Detected!"
    elif is_weekend:
        multiplier = 1.20 # +20% price
        message = "📈 Elevated Demand: Weekend Pricing Applied."
        
    return multiplier, message

try:
    model, model_columns = load_artifacts()
except:
    st.error("Model files not found! Did you run train_model.py?")
    st.stop()

# --- APP LAYOUT ---
st.set_page_config(page_title="UrbanYield AI", page_icon="🏠", layout="wide")

st.title("🏠 UrbanYield: AI Property Optimizer")
st.markdown("### Optimize your Airbnb listing with Data Science & GenAI")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("💰 Price Predictor")
    st.info("Enter your property details to get the optimal nightly rate.")
    
    # Inputs
    bedrooms = st.slider("Bedrooms", 1, 10, 2)
    beds = st.slider("Beds", 1, 10, 2)
    accommodates = st.slider("Accommodates (People)", 1, 16, 4)
    room_type = st.selectbox("Room Type", ["Entire home/apt", "Private room", "Shared room", "Hotel room"])
    amenity_count = st.number_input("Number of Amenities", value=10)
    rating = st.slider("Current Rating (if any)", 0.0, 5.0, 4.8)
    
    # --- PREDICTION LOGIC ---
    if st.button("Predict Price"):
        # 1. Prepare Input Data
        # We create the variable HERE, inside the button block
        input_data = pd.DataFrame({
            'bedrooms': [bedrooms],
            'beds': [beds],
            'accommodates': [accommodates],
            'amenity_count': [amenity_count],
            'number_of_reviews': [10], 
            'review_scores_rating': [rating],
            'room_type_Private room': [1 if room_type == "Private room" else 0],
            'room_type_Shared room': [1 if room_type == "Shared room" else 0],
            'room_type_Hotel room': [1 if room_type == "Hotel room" else 0],
        })

        # Align columns
        input_data = input_data.reindex(columns=model_columns, fill_value=0)
        
        # 2. Get Base Prediction from XGBoost
        base_price = model.predict(input_data)[0]
        
        # 3. Apply the "Real World" Event Factor
        multiplier, reason = get_event_factor()
        final_price = base_price * multiplier

        # 4. Display Results
        st.success(f"💎 Recommended Nightly Price: **${final_price:.2f}**")
        st.caption(f"ℹ️  Pricing Logic: Base (${base_price:.0f}) x {multiplier} ({reason})")

with col2:
    st.subheader("✨ AI Listing Writer (Agent)")
    st.info("Turn a boring description into a high-converting listing.")
    
    user_desc = st.text_area("Enter your basic description:", "Clean room, good location, wifi available.")
    
    if st.button("Generate Pro Description"):
        if "PASTE_YOUR" in GOOGLE_API_KEY:
            st.error("Please put your Gemini API Key in the code!")
        else:
            with st.spinner("AI Agent is writing..."):
                llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=GOOGLE_API_KEY)
                
                # --- NEW STRUCTURED PROMPT ---
                template = """
                You are an expert Copywriter for Real Estate.
                Rewrite the provided property description to be professional, high-converting, and structured.
                
                Follow this exact format:
                1. **Headline**: A catchy, SEO-friendly title (max 10 words).
                2. **The Experience**: A concise, engaging summary (max 3 sentences).
                3. **Key Highlights**: A bulleted list of the best features.
                
                Original Description: {description}
                """
                
                prompt = PromptTemplate(template=template, input_variables=["description"])
                chain = prompt | llm
                
                response = chain.invoke({"description": user_desc})
                
                st.markdown("### 📝 AI Suggestion:")
                st.markdown(response.content) # Using markdown() ensures bullet points render correctly