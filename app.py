import streamlit as st
import joblib
import pandas as pd

# Load your "Brain"
model = joblib.load('flight_price_model.pkl')

st.title("✈️ Flight Price Predictor")

# Create simple inputs for the user
airline = st.selectbox("Select Airline", ["AirAsia", "Air_India", "GO_FIRST", "Indigo", "SpiceJet", "Vistara"])
source = st.selectbox("Source City", ["Bangalore", "Chennai", "Delhi", "Hyderabad", "Kolkata", "Mumbai"])
duration = st.number_input("Flight Duration (Hours)", min_value=0.0, max_value=50.0, value=5.0)

# Create a 'Predict' button
if st.button("Predict Price"):
    # This creates a dummy table. 
    # NOTE: You may need to add all columns used in your training (like days_left, class, etc.)
    input_data = pd.DataFrame({'duration': [duration]}) 
    
    # Predict!
    prediction = model.predict(input_data)
    st.success(f"Estimated Price: ₹{int(prediction[0])}")
