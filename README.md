# AGRI AID - Precision Agriculture Platform

![Agri Aid Dashboard Preview](static/images/dashboard_preview.png)

## Project Overview
**Agri Aid** is an award-winning precision agriculture platform designed to empower farmers with data-driven insights. By leveraging Machine Learning and real-time data, the platform helps optimize crop selection, nutrient management, and market timing to maximize productivity and profitability.


## Key Features

### 1. Crop Recommendation System
Uses a **Random Forest Classifier** to suggest the most suitable crop for a specific piece of land based on:
- Soil Nutrients (Nitrogen, Phosphorus, Potassium)
- Environmental conditions (Temperature, Humidity, pH, Rainfall)
- Supports 22+ crop varieties including Rice, Maize, Chickpea, Kidney Beans, etc.

### 2. Fertilizer Recommendation System
Provides tailored fertilizer suggestions by analyzing:
- Current soil nutrient levels.
- Crop requirements.
- Soil type (Sandy, Loamy, Black, etc.).

### 3. Crop Price Forecasting
Predicts wholesale price trends for **23 different commodities** across India.
- Visualizes market trends using interactive charts.
- Helps farmers decide the best time to sell their harvest.
- Powered by individual **Random Forest Regressors** for each commodity.

### 4. Krushi Talk (AI Chatbot)
An intelligent assistant powered by **Google Gemini AI**.
- Answers agricultural queries in real-time.
- Provides advice on pest control, modern farming techniques, and government schemes.

## Technical Stack

![Agri Aid Architecture](static/images/architecture_diagram.png)

- **Backend**: Flask (Python)
- **Machine Learning**: Scikit-Learn (Random Forest)
- **Frontend**: HTML5, CSS3 (Modern Glassmorphism), JavaScript (Chart.js)
- **API Integration**: Google Gemini API, OpenWeatherMap API (Weather Widget)
- **Data Handling**: Pandas, NumPy

---

## Setup & Installation

### 1. Prerequisites
- Python 3.10 or higher.
- A stable internet connection for the Chatbot and Weather features.

### 2. Installation
1. Clone the repository or navigate to the project folder.
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Environment Configuration
The platform uses Google Gemini for the chatbot. You must provide your own API key:
1. Create a `.env` file in the `AgriAid` folder (already created for you).
2. Add your key: `GEMINI_API_KEY=your_actual_key_here`.
3. Save the file.

### 4. Model Training
If the `.pkl` files are not present in `static/models/`, run the training script:
```bash
python models_trainer.py
```

### 5. Running the Application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your web browser.

---

## Project Credits
- **Developed by**: Pranoti Prabhakar Patil & Nayana J
- **Guided by**: Prof. Shradha Naik
- **Institution**: B.M.S College of Engineering, Bengaluru
