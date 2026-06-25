# 🏠 House Price Prediction using Machine Learning

A complete end-to-end Machine Learning project that predicts house prices based on different property features such as area, bedrooms, bathrooms, parking, furnishing status, and other amenities.

The project includes the complete Machine Learning pipeline in **Jupyter Notebook** and an interactive **Streamlit Web Application** for real-time house price prediction.

---

# 🌐 Live Demo

🔗 https://house-price-prediction-rupali.streamlit.app/

---

# 📌 Project Overview

The objective of this project is to predict the estimated price of a house using Machine Learning.

The complete workflow includes:

- Data preprocessing
- Feature engineering
- Feature scaling
- Model training
- Model evaluation
- Model deployment using Streamlit

Users simply enter the house details, and the trained model instantly predicts the estimated market price.

---

# ✨ Features

- 🏠 Predict house prices instantly
- 📊 Machine Learning based prediction
- 📐 Interactive user input form
- 📈 Feature scaling using StandardScaler
- 🤖 Linear Regression model
- ⚠️ Input validation
- 🎨 Clean and responsive Streamlit UI
- 🌐 Live deployment using Streamlit Community Cloud

---

# 🛠️ Tech Stack

- Python
- Jupyter Notebook
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib

---

# 📂 Dataset

Dataset Used:

**Housing.csv**

The dataset contains multiple house attributes used to train the prediction model.

---

# 📊 Features Used

The model uses the following input features:

- 📐 Area
- 🛏 Bedrooms
- 🚿 Bathrooms
- 🏢 Stories
- 🚗 Parking
- 🛣 Main Road Access
- 🛋 Guest Room
- 🏠 Basement
- ♨ Hot Water Heating
- ❄ Air Conditioning
- 📍 Preferred Area
- 🪑 Furnishing Status

---

# 🤖 Machine Learning Workflow

The Machine Learning model was developed in **Jupyter Notebook** using the following workflow:

### Step 1
Data Loading

### Step 2
Data Exploration (EDA)

### Step 3
Data Cleaning

### Step 4
Feature Selection

### Step 5
Categorical Data Encoding

### Step 6
Feature Scaling using StandardScaler

### Step 7
Train-Test Split

### Step 8
Model Training using Linear Regression

### Step 9
Model Evaluation

### Step 10
Model Saving using Joblib

- house_price_model.pkl
- scaler.pkl

### Step 11

Deployment using Streamlit

---

# 📈 Model Performance

| Metric | Value |
|---------|-------|
| Algorithm | Linear Regression |
| R² Score | 0.65 |

The trained model is saved using **Joblib** and integrated with the Streamlit web application for real-time predictions.

---

# 📓 Jupyter Notebook

The complete Machine Learning implementation is available in:

**House_Price_Prediction.ipynb**

The notebook contains:

- Data preprocessing
- Data visualization
- Feature engineering
- Feature scaling
- Model training
- Model evaluation
- Model saving

---

# 📸 Application Screenshots

## Home Page

<img width="1882" height="802" alt="image" src="https://github.com/user-attachments/assets/c4bb63f6-65e9-4584-9c0d-b2febdfd5204" />



---

## Prediction Result

<img width="1661" height="655" alt="image" src="https://github.com/user-attachments/assets/1f2d7716-1026-45e6-87d5-bfd6ef686af7" />


---

# 📁 Project Structure

```
House-Price-Prediction/
│
├── app.py
├── House_Price_Prediction.ipynb
├── house_price_model.pkl
├── scaler.pkl
├── Housing.csv
├── requirements.txt
└── README.md
```

---

# 🚀 Installation

## Clone the Repository

```bash
git clone [https://github.com/YOUR_GITHUB_USERNAME/House-Price-Prediction.git](https://github.com/Rupali5253/House-Price-Prediction/edit/main/README.md)
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 🌍 Live Web Application

The deployed application is available here:

https://house-price-prediction-rupali.streamlit.app/

---

# 🎯 Future Improvements

- Improve prediction accuracy using advanced Machine Learning algorithms.
- Compare multiple regression models.
- Add interactive data visualizations.
- Integrate map-based location features.
- Build a user authentication system.
- Deploy using Docker and cloud services.

---

# 👩‍💻 Developed by

**Rupali Rathore**
