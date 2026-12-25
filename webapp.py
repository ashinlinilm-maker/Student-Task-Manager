import streamlit as st
import sqlite3

# Page settings
st.set_page_config(
    page_title="Student Task Manager",
    page_icon="📚",
    layout="centered"
)

# Connect to database
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

# Create database table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    completed INTEGER DEFAULT 0
)
""")
conn.commit()

# Main heading
st.title("📚 Student Task Manager")
st.write("Manage your daily study tasks easily!")

st.divider()

# Add task section
st.header("➕ Add New Task")

new_task = st.text_input("Enter your task")

if st.button("Add Task"):
    if new_task.strip():
        cursor.execute(
            "INSERT INTO tasks (name) VALUES (?)",
            (new_task,)
        )
        conn.commit()
        st.success("Task added successfully!")
        st.rerun()
    else:
        st.warning("Please enter a task.")

st.divider()

# View tasks section
st.header("📝 My Tasks")

cursor.execute("SELECT * FROM tasks")
records = cursor.fetchall()

if not records:
    st.info("No tasks available. Add your first task!")
else:
    for task in records:
        task_id = task[0]
        name = task[1]
        completed = task[2]

        col1, col2, col3 = st.columns([3, 1, 1])

        with col1:
            if completed:
                st.write("✅ " + name)
            else:
                st.write("⏳ " + name)

        with col2:
            if not completed:
                if st.button("Complete", key=f"done{task_id}"):
                    cursor.execute(
                        "UPDATE tasks SET completed=1 WHERE id=?",
                        (task_id,)
                    )
                    conn.commit()
                    st.rerun()

        with col3:
            if st.button("Delete", key=f"del{task_id}"):
                cursor.execute(
                    "DELETE FROM tasks WHERE id=?",
                    (task_id,)
                )
                conn.commit()
                st.rerun()

st.divider()

# Summary
cursor.execute("SELECT COUNT(*) FROM tasks")
total = cursor.fetchone()[0]

cursor.execute(
    "SELECT COUNT(*) FROM tasks WHERE completed=1"
)
completed_count = cursor.fetchone()[0]

st.subheader("📊 Task Summary")
st.write("Total Tasks:", total)
st.write("Completed Tasks:", completed_count)
st.write("Pending Tasks:", total - completed_count)

conn.close()