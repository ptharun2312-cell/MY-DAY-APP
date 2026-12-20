import streamlit as st

st.set_page_config(page_title="MyDay App", page_icon="🔥")
def play_sound(url):
    st.audio("https://actions.google.com/sounds/v1/alarms/beep_short.ogg", autoplay=True)


st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
}
h1, h2, h3, p, label {
    color: white !important;
}
section[data-testid="stSidebar"] {
    background-color: #1a1a2e;
}
.stButton > button {
    background-color: #ff6b6b;
    color: white;
    border-radius: 20px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🔥 MyDay App")

menu = st.sidebar.selectbox("Select Pannu", ["Home", "Trip Planner", "Expense Splitter", "Study Planner"])

if menu == "Home":
    st.header("Vanakkam! 👋")
    st.write("Left side la irundhu oru section select pannu.")
    if st.button("🔊 Sound Test Pannu"):
        play_sound("https://www.soundjay.com/buttons/sounds/button-09a.mp3")
        st.success("Sound ketucha da?")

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
    names = st.text_input("Perugal, comma potu podu", "Tharun, Amma, Appa, Anna")
    people = [n.strip() for n in names.split(",") if n.strip()]
    amounts = []
    for name in people:
        amt = st.number_input(f"{name} evlo selavu panna? (₹)", 0, 100000, 0, key=name)
        amounts.append(amt)
    if people and st.button("Calculate Pannu"):
        play_sound("https://www.soundjay.com/buttons/sounds/button-09a.mp3")
        total = sum(amounts)
        share = total / len(people)
        st.success(f"Total Selavu: ₹{total}")
        st.info(f"Oru aal share: ₹{share:.0f}")
        for name, amt in zip(people, amounts):
            balance = amt - share
            if balance > 0:
                st.write(f"✅ **{name}** ku ₹{balance:.0f} thirumba varanum")
            elif balance < 0:
                st.write(f"🔴 **{name}** ₹{abs(balance):.0f} kudukkanum")
            else:
                st.write(f"👍 **{name}** correct ah kuduthutaanga")

elif menu == "Study Planner":
    st.header("📚 Study Planner")
    subject = st.text_input("Subject peru", "Maths")
    target_hours = st.number_input("Innaiku target hours", 1, 12, 3)
    done_hours = st.slider("Evlo hours mudichita?", 0, int(target_hours), 0)
    progress = done_hours / target_hours
    st.progress(progress)
    st.write(f"**{subject}:** {done_hours} / {target_hours} hours mudinjidhu")
    if done_hours >= target_hours:
        st.success("🔥 Target complete da! Super!")
        st.balloons()
        play_sound("https://www.soundjay.com/buttons/sounds/button-09a.mp3")
    else:
        st.info(f"Innum {target_hours - done_hours} hours iruku, mudichidu!")
    st.subheader("✅ Innaiku Tasks")
    task1 = st.checkbox("DSA 3 problems")
    task2 = st.checkbox("App project work")
    task3 = st.checkbox("Revision")
    done = sum([task1, task2, task3])
    st.write(f"Tasks mudinjadhu: **{done} / 3**")

        
