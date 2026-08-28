# =========================
# Import Libraries
# =========================
import streamlit as st
import numpy as np
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# Page Config
# =========================
st.set_page_config(page_title="Car Price Predictor", page_icon="🚗")

# =========================
# Load Model & Data
# =========================
model = pickle.load(open('model.pkl', 'rb'))
df = pd.read_csv("CarPrice_Assignment.csv")

# =========================
# Title
# =========================
st.title("🚗 Car Price Prediction App")
st.write("Predict car price and explore data insights")

st.divider()

# =========================
# Input Section
# =========================
col1, col2 = st.columns(2)

with col1:
    enginesize = st.number_input("Engine Size", 50, 500, 120)
    curbweight = st.number_input("Curb Weight", 1000, 5000, 2500)
    citympg = st.number_input("City MPG", 10, 50, 25)

with col2:
    horsepower = st.number_input("Horsepower", 40, 300, 100)
    carwidth = st.number_input("Car Width", 60.0, 80.0, 65.0)
    highwaympg = st.number_input("Highway MPG", 10, 60, 30)

# =========================
# Prediction
# =========================
if st.button("🚀 Predict Price"):
    input_data = np.array([[enginesize, horsepower, curbweight, carwidth, citympg, highwaympg]])
    prediction = model.predict(input_data)
    st.success(f"💰 Estimated Price: ₹ {round(prediction[0], 2)}")

st.divider()

# =========================
# 📊 GRAPHS SECTION
# =========================
st.subheader("📊 Data Visualizations")

# 1️⃣ Price Distribution
st.write("### Price Distribution")
fig1, ax1 = plt.subplots()
sns.histplot(df['price'], kde=True, ax=ax1)
st.pyplot(fig1)

# 2️⃣ Engine Size vs Price
st.write("### Engine Size vs Price")
fig2, ax2 = plt.subplots()
sns.scatterplot(x='enginesize', y='price', data=df, ax=ax2)
st.pyplot(fig2)

# 3️⃣ Feature Importance
st.write("### Feature Importance")
features = ['enginesize','horsepower','curbweight','carwidth','citympg','highwaympg']
importance = model.feature_importances_

fig3, ax3 = plt.subplots()
sns.barplot(x=importance, y=features, ax=ax3)
st.pyplot(fig3)

# =========================
# Footer
# =========================
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit")