import streamlit as st

st.set_page_config(page_title="MyDay App", page_icon="🔥")
st.title("🔥 MyDay App")

menu = st.sidebar.selectbox("Select Pannu", ["Home", "Trip Planner", "Expense Splitter", "Study Planner"])

if menu == "Home":
    st.header("Vanakkam! 👋")
    st.write("Left side la irundhu oru section select pannu.")

elif menu == "Trip Planner":
    st.header("✈️ Family Trip Plan")
    st.write("**Day 1-2:** Trichy → Kodaikanal")
    st.write("**Day 3:** Kodaikanal → Madurai")
    st.write("**Day 4:** Madurai → Thanjavur")
    st.write("**Day 5-6:** Thanjavur → Chennai Velachery + SRM KTR")
    st.write("**Day 7:** Chennai → Trichy")

    st.subheader("💰 Budget Calculator")
    people = st.number_input("Evlo per?", 1, 20, 4)
    room = st.number_input("Room selavu (₹)", 0, 100000, 15000)
    food = st.number_input("Food selavu (₹)", 0, 100000, 12000)
    petrol = st.number_input("Petrol / Travel (₹)", 0, 100000, 10000)

    total = room + food + petrol
    st.success(f"Total Budget: ₹{total}")
    st.info(f"Oru aaluku: ₹{total // people}")

elif menu == "Expense Splitter":
    st.header("💸 Expense Splitter")
    st.write("Adutha step la varum.")

elif menu == "Study Planner":
    st.header("📚 Study Planner")
    st.write("Adutha step la varum.")
