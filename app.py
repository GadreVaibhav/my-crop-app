import streamlit as st
import pandas as pd
import numpy as np
import pickle
# --- ADD THIS SECTION FOR BACKGROUND ---
def add_bg_from_url():
    st.markdown(
         f"""
         <style>
         .stApp {{
             background-image: url("https://images.unsplash.com/photo-1500382017468-9049fed747ef?ixlib=rb-4.0.3&auto=format&fit=crop&w=1920&q=80");
             background-attachment: fixed;
             background-size: cover;
         }}
         
         /* This makes the main content area slightly white so you can read the text */
         [data-testid="stMainViewContainer"] > div:nth-child(1) {{
             background-color: rgba(255, 255, 255, 0.7);
             padding: 30px;
             border-radius: 15px;
         }}
         </style>
         """,
         unsafe_allow_html=True
     )

add_bg_from_url()
# ---------------------------------------

# ... the rest of your code stays the same ...
# Load the model
model = pickle.load(open('crop_model.pkl', 'rb'))

st.set_page_config(page_title="AgriSmart Dashboard", layout="wide")

# --- SIDEBAR INPUTS ---
st.sidebar.title("🌿 Soil Sensors")
st.sidebar.info("Enter data from soil tests and weather stations.")

n = st.sidebar.slider("Nitrogen (N)", 0, 150, 50)
p = st.sidebar.slider("Phosphorus (P)", 0, 150, 50)
k = st.sidebar.slider("Potassium (K)", 0, 200, 50)
temp = st.sidebar.number_input("Temperature (°C)", 0.0, 50.0, 25.0)
hum = st.sidebar.number_input("Humidity (%)", 0.0, 100.0, 50.0)
ph = st.sidebar.slider("Soil pH", 0.0, 14.0, 7.0)
rain = st.sidebar.number_input("Rainfall (mm)", 0.0, 500.0, 100.0)

# --- MAIN PAGE ---
st.title("🚜 Precision Agriculture Dashboard")
st.markdown("---")

if st.sidebar.button("Analyze Soil & Predict"):
    features = np.array([[n, p, k, temp, hum, ph, rain]])
    
    # Prediction logic
    prediction = model.predict(features)[0]
    probs = model.predict_proba(features)[0]
    max_prob = max(probs) * 100

    # Display Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Recommended Crop", prediction.upper())
    # Display an image based on the prediction
    if prediction == 'rice':
        st.image("https://images.unsplash.com/photo-1536633390017-5c331b9c97af?w=800", caption="Healthy Rice Field")
    elif prediction == 'maize':
        st.image("https://images.unsplash.com/photo-1551730459-92db2a308d6a?w=800", caption="Corn/Maize Plantation")
    elif prediction == 'grapes':
        st.image("https://images.unsplash.com/photo-1506302393652-f19487c6426c?w=800", caption="Vineyard")
    # You can add more 'elif' for other crops here!
    col2.metric("Confidence Score", f"{max_prob:.1f}%")
    col3.metric("Soil Health", "Optimal" if 6.0 <= ph <= 7.5 else "Requires Attention")

    # Display Charts
    st.markdown("### 📊 Crop Suitability Analysis")
    prob_df = pd.DataFrame({'Crop': model.classes_, 'Suitability': probs})
    st.bar_chart(prob_df.set_index('Crop'))

    # Simple Expert Advice
    st.info(f"**Expert Advice:** Based on your rainfall of {rain}mm, {prediction} is an excellent choice for water efficiency.")
else:
    st.warning("Please adjust the sensors in the sidebar and click 'Analyze'.")