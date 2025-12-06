# 🏠 UrbanYield: AI Property Optimizer

An intelligent Airbnb pricing and listing optimization platform that leverages Machine Learning and Generative AI to help property owners maximize their rental income.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red.svg)
![XGBoost](https://img.shields.io/badge/ML-XGBoost-green.svg)
![LangChain](https://img.shields.io/badge/GenAI-LangChain-purple.svg)

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [How to Run](#-how-to-run)
- [Usage](#-usage)
- [Tech Stack](#-tech-stack)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **💰 Price Predictor** | ML-powered optimal nightly rate prediction using XGBoost |
| **✨ AI Listing Writer** | GenAI-powered description generator using Google Gemini |
| **📈 Dynamic Pricing** | Automatic price adjustments based on weekends and holiday seasons |
| **🔄 ETL Pipeline** | Complete data ingestion and cleaning pipeline |

---

## 📁 Project Structure

```
UrbanYield/
├── data/
│   ├── raw/              # Raw data files (e.g., listings.csv.gz)
│   └── processed/        # Cleaned and processed data
├── notebooks/            # Jupyter notebooks for exploration
├── src/
│   ├── etl/
│   │   ├── ingest_data.py    # Data ingestion to PostgreSQL
│   │   └── clean_data.py     # Data cleaning and transformation
│   ├── models/
│   │   ├── train_model.py    # XGBoost model training
│   │   ├── price_predictor.pkl   # Trained model file
│   │   └── model_columns.pkl     # Model feature columns
│   └── dashboard/
│       └── app.py            # Streamlit web application
├── .env                  # Environment variables (create this)
├── .gitignore
├── requirement.txt       # Python dependencies
└── README.md
```

---

## 🔧 Prerequisites

Before running this project, ensure you have:

1. **Python 3.8+** installed
2. **PostgreSQL** database server running
3. **Google Gemini API Key** (for AI Listing Writer feature)
4. **Airbnb Listings Dataset** (CSV file in gzip format)

---

## 📦 Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd UrbanYield
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirement.txt
```

---

## ⚙️ Configuration

### Step 1: Create PostgreSQL Database

```sql
CREATE DATABASE urbanyield_db;
```

### Step 2: Set Up Environment Variables

Create a `.env` file in the project root with the following content:

```env
# Database Configuration
DB_USER=postgres
DB_PASS=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=urbanyield_db

# Google Gemini API Key
GOOGLE_API_KEY=your_gemini_api_key_here
```

> **Note:** Get your Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

### Step 3: Download Dataset

1. Download the Airbnb listings dataset (CSV in gzip format)
2. Place the file at: `data/raw/listings.csv.gz`

---

## 🚀 How to Run

Follow these steps **in order** to run the complete pipeline:

### Step 1: Ingest Raw Data

Load the raw CSV data into PostgreSQL:

```bash
python src/etl/ingest_data.py
```

**Expected Output:**
```
🚀 Starting Database Load Process...
📖 Reading CSV into Pandas (this may take a moment)...
✅ Data Loaded into DataFrame. Shape: (xxxxx, 21)
⏳ Loading data into PostgreSQL...
🎉 Success! Data is now in the 'raw_listings' table.
```

### Step 2: Clean and Transform Data

Process the raw data for machine learning:

```bash
python src/etl/clean_data.py
```

**Expected Output:**
```
🧹 Starting Data Cleaning Pipeline...
📥 Fetching raw data from SQL...
   Rows fetched: xxxxx
⚙️  Transforming data...
📤 Saving cleaned data to 'processed_listings' table...
🎉 Success! Data is cleaned and ready for AI.
```

### Step 3: Train the ML Model

Train the XGBoost price prediction model:

```bash
python src/models/train_model.py
```

**Expected Output:**
```
🧠 Starting Model Training...
📥 Loading data from 'processed_listings'...
🏋️  Training XGBoost Model (this might take a few seconds)...
✅ Model Trained!
   - Mean Absolute Error: $XX.XX (On average, we are off by this much)
   - Accuracy Score (R2): 0.XX
💾 Model saved to src/models/price_predictor.pkl
```

### Step 4: Launch the Dashboard

Run the Streamlit web application:

```bash
streamlit run src/dashboard/app.py
```

The dashboard will open in your browser at `http://localhost:8501`

---

## 📖 Usage

### 💰 Price Predictor

1. Navigate to the **Price Predictor** section
2. Adjust the property details:
   - Number of bedrooms
   - Number of beds
   - Guest capacity
   - Room type
   - Amenity count
   - Current rating
3. Click **"Predict Price"** to get the optimal nightly rate
4. View the base price and any dynamic adjustments (weekend/holiday multipliers)

### ✨ AI Listing Writer

1. Navigate to the **AI Listing Writer** section
2. Enter your basic property description
3. Click **"Generate Pro Description"**
4. Receive a professionally structured listing with:
   - SEO-friendly headline
   - Engaging experience summary
   - Key highlights as bullet points

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| **Language** | Python 3.8+ |
| **Web Framework** | Streamlit |
| **Machine Learning** | XGBoost, scikit-learn |
| **GenAI** | LangChain, Google Gemini |
| **Database** | PostgreSQL |
| **Data Processing** | Pandas, SQLAlchemy |
| **Visualization** | Plotly, Matplotlib |

---

## 📝 Environment Variables Reference

| Variable | Description |
|----------|-------------|
| `DB_USER` | PostgreSQL username |
| `DB_PASS` | PostgreSQL password |
| `DB_HOST` | Database host (default: localhost) |
| `DB_PORT` | Database port (default: 5432) |
| `DB_NAME` | Database name |
| `GOOGLE_API_KEY` | Google Gemini API key |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

<p align="center">
  Made with ❤️ for property owners everywhere
</p>
