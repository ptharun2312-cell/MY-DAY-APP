import streamlit as st

st.set_page_config(page_title="MyDay App", page_icon="🔥")
st.title("🔥 MyDay App")
st.write("Trip, Expense, Study - Ellame Oru App La!")

menu = st.sidebar.selectbox(
    "Select Pannu",
    ["Home", "Trip Planner", "Expense Splitter", "Study Planner"]
)

if menu == "Home":
    st.header("Vanakkam! 👋")
    st.write("Left side la irundhu oru section select pannu.")
elif menu == "Trip Planner":
    st.header("✈️ Trip Planner")
    st.write("Inga namma trip plan varum.")
elif menu == "Expense Splitter":
    st.header("💸 Expense Splitter")
    st.write("Inga selavu calculation varum.")
elif menu == "Study Planner":
    st.header("📚 Study Planner")
    st.write("Inga study target varum.")
