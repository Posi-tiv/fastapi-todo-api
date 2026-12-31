import sqlite3

connection = sqlite3.connect("tasks.db")
connection.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL
    )
""")
# connection.execute(
#     "INSERT INTO tasks (task) VALUES (?)",
#     ("Study Python",)
# )
connection.commit()
connection.close()

# cursor = connection.execute("SELECT * FROM tasks")
# tasks = cursor.fetchall()

# for task in tasks:
#     print(task)

# connection.close()

def get_tasks():
    connection = sqlite3.connect("tasks.db")
    cursor = connection.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    connection.close()
    return tasks

def save_task(task):
    connection = sqlite3.connect("tasks.db")
    connection.execute(
        "INSERT INTO tasks (task) VALUES (?)",
        (task,)
    )
    connection.commit()
    connection.close()  

def remove_task(task_id):
    connection = sqlite3.connect("tasks.db")
    cursor = connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )
    connection.commit()
    deleted = cursor.rowcount
    connection.close()
    return deleted

def update_task(task_id, task):
   connection = sqlite3.connect("tasks.db")
   cursor = connection.execute(
       "UPDATE tasks SET task = ? WHERE id = ?",
       (task, task_id)
    )
   connection.commit()
   updated = cursor.rowcount
   connection.close()
   return updated