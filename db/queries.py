CREATE_TABLE_TASK = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        datetime TEXT
    )
"""

INSERT_TAKS = 'INSERT INTO tasks (task, datetime) VALUES (?, ?)'

SELECT_TASK = 'SELECT id, task, completed, datetime FROM tasks'

SELECT_TASKS_COMPLETED = 'SELECT id, task, completed, datetime FROM tasks WHERE completed = 1'

SELECT_TASKS_UNCOMPLETED = 'SELECT id, task, completed, datetime FROM tasks WHERE completed = 0'

UPDATE_TASK = 'UPDATE tasks SET task = ?, datetime = ? WHERE id = ?'

DELETE_TASK = 'DELETE FROM tasks WHERE id = ?'

DELETE_ALL = 'DELETE FROM tasks'

UPDATE_COMPLETED = 'UPDATE tasks SET completed = ? WHERE id = ?'

DELETE_COMPLETED = 'DELETE FROM tasks WHERE completed = 1'