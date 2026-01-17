import streamlit as st

st.title("🌡️ Temperature Converter")
st.write("Convert temperature between Celsius and Fahrenheit")

temperature = st.number_input("Enter temperature value")

conversion_type = st.selectbox(
    "Select conversion",
    ("Celsius to Fahrenheit", "Fahrenheit to Celsius")
)

if st.button("Convert"):
    if conversion_type == "Celsius to Fahrenheit":
        result = (temperature * 9/5) + 32
        st.success(f"{temperature} °C = {result:.2f} °F")
    else:
        result = (temperature - 32) * 5/9
        st.success(f"{temperature} °F = {result:.2f} °C")

