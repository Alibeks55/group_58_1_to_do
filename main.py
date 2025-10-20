import flet as ft 
from db import maim_db
from datetime import datetime


def main(page: ft.Page):
    page.title = 'ToDo list'
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column(spacing=10)

    def load_task():
        task_list.controls.clear()
        for task_id, task_text, task_dt in maim_db.get_tasks():
            task_list.controls.append(create_task_row(task_id=task_id, task_text=task_text, task_dt=task_dt))
        page.update()


    def create_task_row(task_id, task_text, task_dt):
        task_field = ft.TextField(value=task_text, read_only=True, expand=True)
        task_date = ft.TextField(value=task_dt, read_only=True)

        def enable_edit(_):
            task_field.read_only = False
            task_field.update()

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, tooltip="Редактировать", on_click=enable_edit, icon_color=ft.Colors.GREEN_700)

        def save_task(_):
            new_datetime = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            maim_db.update_task(task_id=task_id, new_task=task_field.value, new_dt=new_datetime)
            task_field.read_only = True
            task_field.update()
            task_date.value = new_datetime
            page.update()

        save_button = ft.IconButton(icon=ft.Icons.SAVE_ALT_ROUNDED, tooltip='Сохранить', on_click=save_task)

        def delete_task(_):
            maim_db.delete_task(task_id)
            load_task()
        
        delete_button = ft.IconButton(icon=ft.Icons.DELETE, tooltip='Ударить', on_click=delete_task, icon_color=ft.Colors.RED)

        return ft.Row([task_field, task_date ,edit_button, save_button, delete_button])

    def add_task(_):
        if task_input.value:
            task = task_input.value
            task_id = maim_db.add_task(task)
            task_dt = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            task_list.controls.append(create_task_row(task_id=task_id, task_text=task, task_dt=task_dt))
            task_input.value = ''
            page.update()

    def delete_all(_):
        task_list.controls.clear()
        maim_db.delete_all()
        page.update()

    task_input = ft.TextField(label='Введите новую задачу', expand=True, on_submit=add_task)
    add_button = ft.IconButton(icon=ft.Icons.ADD, tooltip='Добавить задачу', on_click=add_task )
    delete_all_button = ft.IconButton(icon=ft.Icons.DELETE, tooltip='Ударить все задачи', on_click=delete_all, icon_color=ft.Colors.RED)

    page.add(ft.Row([task_input, add_button]), task_list,delete_all_button)

    load_task()


if __name__ == '__main__':
    maim_db.init_db()
    ft.app(target=main)