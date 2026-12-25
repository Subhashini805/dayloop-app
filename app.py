import streamlit as st
import time
from datetime import date

st.set_page_config(page_title="DayLoop", page_icon="🔁", layout="wide")

st.title("🔁 DayLoop")
st.write("Your daily dashboard for tasks, expenses, habits, focus and mood.")
st.caption(str(date.today()))

if "todos" not in st.session_state:
    st.session_state.todos = []
if "expenses" not in st.session_state:
    st.session_state.expenses = []

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["✅ Todo", "💸 Expenses", "🌱 Habits", "⏰ Focus Timer", "😊 Mood"]
)

with tab1:
    st.subheader("Today's Tasks")
    task = st.text_input("Add a task", placeholder="Example: Study Python for 1 hour")
    if st.button("Add Task"):
        if task.strip():
            st.session_state.todos.append({"task": task, "done": False})
            st.rerun()
    for i, item in enumerate(st.session_state.todos):
        done = st.checkbox(item["task"], value=item["done"], key=f"todo_{i}")
        st.session_state.todos[i]["done"] = done
    if st.session_state.todos:
        completed = sum(1 for t in st.session_state.todos if t["done"])
        st.progress(completed / len(st.session_state.todos))
        st.write(f"Completed {completed} of {len(st.session_state.todos)} tasks")

with tab2:
    st.subheader("Expense Tracker")
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Expense name", placeholder="Example: Lunch")
        category = st.selectbox("Category", ["Food", "Travel", "Shopping", "Study", "Bills", "Other"])
    with col2:
        amount = st.number_input("Amount (₹)", min_value=0, step=10)
    if st.button("Add Expense"):
        if name.strip() and amount > 0:
            st.session_state.expenses.append(
                {"name": name, "category": category, "amount": amount}
            )
            st.rerun()
    if st.session_state.expenses:
        total = sum(e["amount"] for e in st.session_state.expenses)
        st.metric("Total Spent", f"₹{total}")
        st.table(st.session_state.expenses)

with tab3:
    st.subheader("Daily Habits")
    habits = ["Drink 2L water", "Study / Learn something", "Exercise or walk", "No phone for 1 hour", "Sleep early"]
    done_count = 0
    for habit in habits:
        if st.checkbox(habit, key=habit):
            done_count += 1
    st.progress(done_count / len(habits))
    st.write(f"{done_count} of {len(habits)} habits completed today")

with tab4:
    st.subheader("Pomodoro Focus Timer")
    minutes = st.selectbox("Focus time", [5, 10, 15, 25, 45], index=3)
    if st.button("Start Timer"):
        placeholder = st.empty()
        for seconds in range(minutes * 60, -1, -1):
            placeholder.metric("Time left", f"{seconds // 60:02d}:{seconds % 60:02d}")
            time.sleep(1)
        st.success("Time completed. Take a small break!")

with tab5:
    st.subheader("How is your mood today?")
    mood = st.radio("Select one", ["😄 Happy", "🙂 Good", "😐 Okay", "😔 Low", "😫 Stressed"])
    messages = {
        "😄 Happy": "Keep this energy going!",
        "🙂 Good": "A good day to finish one important task.",
        "😐 Okay": "Small steps are still progress.",
        "😔 Low": "Be kind to yourself today. Rest is also productive.",
        "😫 Stressed": "Take a deep breath. Do one task at a time.",
    }
    st.info(messages[mood])
