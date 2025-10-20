CREATE_TABLE_TASK = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        datetime TEXT
    )
"""

INSERT_TAKS = 'INSERT INTO tasks (task, datetime) VALUES (?, ?)'

SELECT_TASK = 'SELECT id, task, datetime FROM tasks'

UPDATE_TASK = 'UPDATE tasks SET task = ?, datetime = ? WHERE id = ?'

DELETE_TASK = 'DELETE FROM tasks WHERE id = ?'

DELETE_ALL = 'DELETE FROM tasks'