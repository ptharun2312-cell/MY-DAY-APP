
   import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="MyDay App", page_icon="🔥")

def play_ehhh():
    components.html("""
    <script>
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = 'sawtooth';
    osc.frequency.setValueAtTime(220, ctx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(110, ctx.currentTime + 0.8);
    gain.gain.setValueAtTime(0.3, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.8);
    osc.connect(gain); gain.connect(ctx.destination);
    osc.start(); osc.stop(ctx.currentTime + 0.8);
    </script>
    """, height=0)

def play_success():
    components.html("""
    <script>
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    [523, 659, 784].forEach((freq, i) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine'; osc.frequency.value = freq;
        gain.gain.value = 0.25;
        osc.connect(gain); gain.connect(ctx.destination);
        osc.start(ctx.currentTime + i * 0.15);
        osc.stop(ctx.currentTime + i * 0.15 + 0.2);
    });
    </script>
    """, height=0)

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #667eea, #764ba2, #f093fb); }
h1, h2, h3, p, label { color: white !important; }
section[data-testid="stSidebar"] { background-color: #1a1a2e; }
.stButton > button { background-color: #ff6b6b; color: white; border-radius: 20px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.title("🔥 MyDay App")
menu = st.sidebar.selectbox("Select Pannu", ["Home", "Quiz", "Trip Planner", "Expense Splitter", "Study Planner"])

if menu == "Home":
    st.header("Vanakkam! 👋")
    st.write("Left side la irundhu oru section select pannu.")
    if st.button("🔊 EHHHH Sound Test"):
        play_ehhh()
        st.success("EHHHH ketucha da? 😂")

elif menu == "Quiz":
    st.header("🧠 Quiz Time!")
    questions = [
        ("Tamil Nadu capital edhu?", ["Madurai", "Chennai", "Trichy", "Coimbatore"], "Chennai"),
        ("Python la print panna edhu use pannuvom?", ["echo", "print()", "console.log", "printf"], "print()"),
        ("India oda national animal?", ["Lion", "Elephant", "Tiger", "Peacock"], "Tiger"),
        ("2 + 2 x 2 = ?", ["8", "6", "4", "10"], "6"),
        ("SRM KTR enga iruku?", ["Velachery", "Kattankulathur", "Madurai", "Trichy"], "Kattankulathur"),
    ]
    score = 0
    answers = []
    for i, (q, options, correct) in enumerate(questions):
        ans = st.radio(f"**Q{i+1}. {q}**", options, key=f"q{i}")
        answers.append(ans)

    if st.button("Submit Pannu 🔥"):
        for i, (q, options, correct) in enumerate(questions):
            if answers[i] == correct:
                score += 1
                st.success(f"Q{i+1} Correct ✅")
            else:
                st.error(f"Q{i+1} Wrong ❌ Correct answer: {correct}")
        st.header(f"Un Score: {score} / {len(questions)}")
        if score == len(questions):
            st.balloons()
            play_success()
            st.success("🔥 Full mark da! Genius!")
        elif score >= 3:
            play_success()
            st.info("Super da, nalla score!")
        else:
            play_ehhh()
            st.warning("EHHHH 😂 Innum try pannu da!")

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
        play_success()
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
    st.progress(done_hours / target_hours)
    st.write(f"**{subject}:** {done_hours} / {target_hours} hours mudinjidhu")
    if done_hours >= target_hours:
        st.success("🔥 Target complete da! Super!")
        st.balloons()
        play_success()
    else:
        st.info(f"Innum {target_hours - done_hours} hours iruku, mudichidu!")
    st.subheader("✅ Innaiku Tasks")
    task1 = st.checkbox("DSA 3 problems")
    task2 = st.checkbox("App project work")
    task3 = st.checkbox("Revision")
    st.write(f"Tasks mudinjadhu: **{sum([task1, task2, task3])} / 3**")     
