import streamlit as st
st.title(" BMI Calculator for Healthy Diet")
st.write("Find out your Body Mass Index in seconds.")
name = st.text_input("Enter your name")
coll, col2 = st.columns(2)
height_cm = coll.number_input("Enter Height (cm)", min_value=100, max_value=250, value=170)
weight_kg = col2.number_input("Weight (kg)", min_value=20,max_value=200, value=65)


if st.button("Calculate my BMI"):
    bmi = weight_kg / (height_cm/ 100) ** 2
    st.write(f"{name}, your BMI is {bmi:.1f}")