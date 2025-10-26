import sqlite3
from db import queries
from config import path_db
from datetime import datetime

def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_TABLE_TASK)
    print("База данных подключена!")
    conn.commit()
    conn.close()

def add_task(task):
    dt = datetime.now()
    dt_str = dt.strftime('%Y-%m-%d %H:%M:%S')
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.INSERT_TAKS, (task , dt_str))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id

def get_tasks(filter_type = 'all'):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    
    if filter_type == 'completed':
        cursor.execute(queries.SELECT_TASKS_COMPLETED)
    elif filter_type == 'uncompleted':
        cursor.execute(queries.SELECT_TASKS_UNCOMPLETED)
    else:
        cursor.execute(queries.SELECT_TASK)
        
    tasks =cursor.fetchall()
    conn.close()
    return tasks

def delete_task(task_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_TASK, (task_id,))
    conn.commit()
    conn.close()

def update_task(task_id, new_task = None, new_dt = None, completed=None,):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    if new_task is not None:
       cursor.execute(queries.UPDATE_TASK, (new_task, new_dt, task_id))
    
    if completed is not None:
       cursor.execute(queries.UPDATE_COMPLETED, (completed, task_id))

    conn.commit()
    conn.close()

def delete_completed(): 
    conn = sqlite3.connect(path_db) 
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_COMPLETED)
    conn.commit()
    conn.close()



def delete_all():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_ALL)
    conn.commit()
    conn.close()


