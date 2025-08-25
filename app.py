import streamlit as st

st.title("🧮 Simple Calculator")

# Input fields
a = st.number_input("Enter Number A", value=0.0)
b = st.number_input("Enter Number B", value=0.0)

# Operation dropdown
operation = st.selectbox("Select Operation", ["Add", "Subtract", "Multiply", "Divide"])

# Button and calculation
if st.button("Calculate"):
    if operation == "Add":
        result = a + b
    elif operation == "Subtract":
        result = a - b
    elif operation == "Multiply":
        result = a * b
    elif operation == "Divide":
        result = "Error: Division by zero" if b == 0 else a / b
    else:
        result = "Unknown operation"

    st.success(f"Result: {result}")
