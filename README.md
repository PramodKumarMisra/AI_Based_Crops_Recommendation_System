# AI Based Crops Recommendation System
This is the AI based Crops recommendation System to help formar to get AI based information in Single Place
The **AI Based Crop Advisory System** is a web-based application designed to help small and marginal farmers make informed decisions about crop selection, soil health, fertilizer use, pest control, and market prices. The system provides personalized, real-time advisory based on location, weather data, and soil conditions.

## Features

- **Crop Advisory**: Recommends crops based on the soil type and season (Kharif or Rabi).
- **Fertilizer Guidance**: Provides recommendations for fertilizers based on the selected crop.
- **Weather Information**: Displays real-time weather information for the user's location.
- **Market Prices**: Tracks and displays current market prices for various crops.
- **Multilingual Support**: Available in **English** and **Hindi** for wider accessibility.



## Prerequisites

Before running the application, you need to have the following installed:

- **Python 3.x**
- **pip** (Python's package installer)
- **Flask**
- **requests** library (for making HTTP requests to external APIs)

## Setup Instructions


### Step 1: Clone the Repository

First, clone the repository to your local machine:

git clone https://github.com/PramodKumarMisra/AI_Based_Crops_Recommendation_System.git
cd smart-crop-advisory


### Step 2: Install Dependencies
Make sure you have the required dependencies installed. You can use a virtual environment to avoid conflicts.
Create a virtual environment (optional but recommended):
  python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


### Step 3: Install Flask and requests:
  pip install flask requests

  
### Step 3: Obtain API Key for Weather Data
To fetch the real-time weather data, you need an OpenWeatherMap API key.
Go to OpenWeatherMap and create a free account.
Navigate to API Keys section and get your API key.
Replace YOUR_ACTUAL_API_KEY in the app.py file with your actual API key.


### Step 4: Run the Application
    puthon app.py

    
### Step 5: Access the Web App :
  http://127.0.0.1:5000/


Thank You
