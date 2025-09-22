import streamlit as st

# App title
st.title("My Streamlit Demo App")

# Sidebar for inputs
st.sidebar.header("User Inputs")

# Text input
user_text = st.sidebar.text_input("Enter some text", "Hello Streamlit!")

# Number input
number = st.sidebar.number_input("Pick a number", min_value=0, max_value=100, value=10)

# Display results
st.subheader("Output")
st.write(f"You entered the text: **{user_text}**")
st.write(f"You selected the number: **{number}**")

# Simple calculation
st.subheader("Simple Calculation")
st.write(f"{number} squared is **{number**2}**")

# Interactive checkbox
if st.checkbox("Show a fun fact"):
    st.info("Streamlit makes it super easy to build and deploy web apps in Python 🚀")

# Interactive button
if st.button("Click Me"):
    st.success("You clicked the button! 🎉")
