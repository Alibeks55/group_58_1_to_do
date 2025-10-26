import flet as ft  
from db import maim_db
from datetime import datetime


def main(page: ft.Page):
    page.title = 'ToDo list'
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column(spacing=10)

    filter_type = 'all'

    def load_task():
        task_list.controls.clear()
        for task_id, task_text, completed, task_dt in maim_db.get_tasks(filter_type):
            task_list.controls.append(create_task_row(task_id=task_id, task_text=task_text, completed=completed, task_dt=task_dt))
        page.update()


    def create_task_row(task_id, task_text, completed, task_dt):
        task_field = ft.TextField(value=task_text, read_only=True, expand=True)
        task_date = ft.TextField(value=task_dt, read_only=True)

        checbox = ft.Checkbox(value=bool(completed), on_change=lambda e: toggle_task(task_id, e.control.value))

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

        return ft.Row([checbox, task_field, task_date ,edit_button, save_button, delete_button])

    def add_task(_):
        if task_input.value:
            task = task_input.value
            task_id = maim_db.add_task(task)
            task_dt = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            task_list.controls.append(create_task_row(task_id=task_id, task_text=task, task_dt=task_dt, completed=None))

            task_input.value = ''
            page.update()

    def toggle_task(taks_id, is_completed):
        maim_db.update_task(task_id=taks_id,completed=int(is_completed))
        load_task()

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_task()

    def delete_completed_task(_):
        maim_db.delete_completed()
        load_task()


    filter_buttons = ft.Row([
        ft.ElevatedButton('Все', on_click=lambda e: set_filter('all')),
        ft.ElevatedButton('В работе', on_click=lambda e: set_filter('uncompleted')),
        ft.ElevatedButton('Готово', on_click=lambda e: set_filter('completed'))
    ],alignment = ft.MainAxisAlignment.SPACE_EVENLY)

    def delete_all(_):
        task_list.controls.clear()
        maim_db.delete_all()
        page.update()

    task_input = ft.TextField(label='Введите новую задачу', expand=True, on_submit=add_task)
    add_button = ft.IconButton(icon=ft.Icons.ADD, tooltip='Добавить задачу', on_click=add_task )
    delete_all_button = ft.IconButton(icon=ft.Icons.DELETE, tooltip='Ударить все задачи', on_click=delete_all, icon_color=ft.Colors.RED)
    delete_completed_button = ft.IconButton(icon=ft.Icons.DELETE_FOREVER_OUTLINED, tooltip='ударить выполненные', on_click=delete_completed_task, icon_color=ft.Colors.RED)   

    page.add(ft.Row([task_input, add_button]),filter_buttons, task_list, 
             ft.Row([delete_all_button, delete_completed_button], alignment=ft.MainAxisAlignment.SPACE_EVENLY))

    load_task()


if __name__ == '__main__':
    maim_db.init_db()
    ft.app(target=main)