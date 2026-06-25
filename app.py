import streamlit as st
import joblib

# Page Settings
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# Custom CSS for Modern UI
st.markdown("""
<style>
/* Main Background */
.stApp {
    background-color: #F4F9FF;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background-color: #0B2447;
}
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* Buttons Styling */
div.stButton > button {
    background-color: #0B2447;
    color: white;
    border-radius: 10px;
    height: 50px;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
    border: none;
    transition: all 0.3s ease;
}

div.stButton > button:hover {
    background-color: #19376D;
    color: white;
    transform: scale(1.02);
}

/* Input Box Styling */
.stNumberInput input, .stSelectbox div[data-baseweb="select"] {
    border-radius: 8px !important;
}

/* Success Result Styling */
.result-box {
    background-color: #E3F2FD;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    border-left: 6px solid #0B2447;
    margin-top: 20px;
}
/* Form Container */
div[data-testid="stHorizontalBlock"]{
    background: white;
    padding:25px;
    border-radius:18px;
    box-shadow:0 8px 20px rgba(0,0,0,0.08);
    border:1px solid #E8EEF5;
    margin-bottom:20px;
}
</style>
""", unsafe_allow_html=True)

# Load Model and Scaler
model = joblib.load("house_price_model.pkl")
scaler = joblib.load("scaler.pkl")

# Main Heading
st.markdown(
    """
    <div style='text-align:center; margin-bottom: 30px;'>
        <h1 style='color:#0B2447; font-size: 42px; margin-bottom: 5px;'>🏠 House Price Prediction</h1>
        <p style='color:gray; font-size: 18px;'>AI-Powered House Price Estimator using Machine Learning</p>
        <hr style='border: 1px solid #E0E0E0;'>
    </div>
    """,
    unsafe_allow_html=True
)

# Sidebar Content
st.sidebar.title("📌 About Project")
st.sidebar.info("""
Predict the estimated market value of a house by entering its key features such as area, bedrooms, parking, furnishing status, and amenities.
""")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🤖 Model Details")
st.sidebar.write("**Algorithm:** Linear Regression")
st.sidebar.write("**R² Score:** 0.65")

st.sidebar.markdown("---")
st.sidebar.markdown("### 👩‍💻 Developed By")
st.sidebar.write("Rupali Rathore")

st.sidebar.markdown("---")

with st.sidebar.expander("📋 Features Used", expanded=False):

    st.markdown("""
- 📐 Area
- 🛏 Bedrooms
- 🚿 Bathrooms
- 🏢 Stories
- 🚗 Parking
- 🛣 Main Road
- 🛋 Guest Room
- 🏠 Basement
- ♨️ Hot Water Heating
- ❄️ Air Conditioning
- 📍 Preferred Area
- 🪑 Furnishing Status
""")

# Layout Configuration for Inputs
st.markdown("<h3 style='color:#0B2447; margin-bottom: 15px;'>🏡 Enter House Details</h3>", unsafe_allow_html=True)

# Container for beautiful grouping
with st.container():
    # 2 Column layout to utilize 'wide' mode perfectly
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        area = st.number_input(
            "📐 Area (Square Feet)",
            min_value=100,
            step=10,
            value=None,
            placeholder="e.g. 1500"
        )

        bedrooms = st.number_input(
            "🛏 Bedrooms",
            min_value=1,
            step=1,
            value=None,
            placeholder="e.g. 3"
        )

        bathrooms = st.number_input(
            "🚿 Bathrooms",
            min_value=1,
            step=1,
            value=None,
            placeholder="e.g. 2"
        )

        stories = st.number_input(
            "🏢 Stories",
            min_value=1,
            step=1,
            value=None,
            placeholder="e.g. 2"
        )

        parking = st.number_input(
            "🚗 Parking Spaces",
            min_value=0,
            step=1,
            value=None,
            placeholder="e.g. 1"
        )

        mainroad = st.selectbox(
            "🛣 Main Road Access",
            ["Select...", "Yes", "No"]
        )
    with col2:
        guestroom = st.selectbox(
            "🛋 Guest Room",
            ["Select...", "Yes", "No"]
        )

        basement = st.selectbox(
            "🏠 Basement",
            ["Select...", "Yes", "No"]
        )

        hotwaterheating = st.selectbox(
            "♨ Hot Water Heating",
            ["Select...", "Yes", "No"]
        )

        airconditioning = st.selectbox(
            "❄ Air Conditioning",
            ["Select...", "Yes", "No"]
        )

        prefarea = st.selectbox(
            "📍 Preferred Area",
            ["Select...", "Yes", "No"]
        )

        furnishingstatus = st.selectbox(
            "🪑 Furnishing Status",
            ["Select...", "Furnished", "Semi-Furnished", "Unfurnished"]
        )

st.markdown("<br>", unsafe_allow_html=True)

# Predict Button Center Alignment
btn_space1, btn_col, btn_space2 = st.columns([2, 1, 2])

with btn_col:
    predict = st.button("🔮 Predict Price")

# Prediction Logic
if predict:
    # 1. Validation check to ensure all values are provided by user
    numerical_inputs = [area, bedrooms, bathrooms, stories, parking]
    categorical_inputs = [mainroad, guestroom, basement, hotwaterheating, airconditioning, prefarea, furnishingstatus]
    
    if any(v is None for v in numerical_inputs) or any(c == "Select..." for c in categorical_inputs):
        st.error("⚠️ Please fill out all property details before predicting the price.")
    else:
        # 2. Convert categorical values into binary markers (1/0)
        mainroad_val = 1 if mainroad == "Yes" else 0
        guestroom_val = 1 if guestroom == "Yes" else 0
        basement_val = 1 if basement == "Yes" else 0
        hotwaterheating_val = 1 if hotwaterheating == "Yes" else 0
        airconditioning_val = 1 if airconditioning == "Yes" else 0
        prefarea_val = 1 if prefarea == "Yes" else 0

        # One-Hot Encoding transformation for Furnishing Status
        semi_furnished = 1 if furnishingstatus == "Semi-Furnished" else 0
        unfurnished = 1 if furnishingstatus == "Unfurnished" else 0

        # Construct input features array
        input_data = [[
            area, bedrooms, bathrooms, stories, mainroad_val,
            guestroom_val, basement_val, hotwaterheating_val, airconditioning_val,
            parking, prefarea_val, semi_furnished, unfurnished
        ]]

        # Apply feature scaling and inference execution
        scaled_data = scaler.transform(input_data)
        prediction = model.predict(scaled_data)
        predicted_price = prediction[0]

        # Format output string according to Indian Currency System denomination
        if predicted_price >= 10000000:
            result = f"₹ {predicted_price / 10000000:.2f} Crore"
        else:
            result = f"₹ {predicted_price / 100000:.2f} Lakhs"

        # Display UI rendering component for calculation output
        st.markdown(
            f"""
            <div class="result-box">
                <h3 style='color: #0B2447; margin: 0;'>🏡 Estimated Market Price</h3>
                <p style='font-size: 32px; font-weight: bold; color: #19376D; margin: 10px 0 0 0;'>{result}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
st.markdown("---")

st.markdown("""
<div style="text-align:center;color:gray;font-size:15px;">
Made with ❤️ using <b>Streamlit</b> and <b>Scikit-Learn</b><br><br>
© 2026 Rupali Rathore
</div>
""", unsafe_allow_html=True)