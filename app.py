import sqlite3

# Connect to database
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    completed INTEGER DEFAULT 0
)
""")
conn.commit()

while True:
    print("\n===== STUDENT TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")

        cursor.execute(
            "INSERT INTO tasks (name) VALUES (?)",
            (task,)
        )
        conn.commit()

        print("Task added successfully!")

    elif choice == "2":
        cursor.execute("SELECT * FROM tasks")
        records = cursor.fetchall()

        print("\nYour Tasks:")

        if not records:
            print("No tasks available.")
        else:
            for row in records:
                status = "Completed" if row[2] else "Pending"
                print(row[0], row[1], "-", status)

    elif choice == "3":
        number = int(input("Enter task ID: "))

        cursor.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (number,)
        )
        conn.commit()

        if cursor.rowcount > 0:
            print("Task completed!")
        else:
            print("Task ID not found!")

    elif choice == "4":
        number = int(input("Enter task ID to delete: "))

        cursor.execute(
            "DELETE FROM tasks WHERE id = ?",
            (number,)
        )
        conn.commit()

        if cursor.rowcount > 0:
            print("Task deleted successfully!")
        else:
            print("Task ID not found!")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

conn.close()