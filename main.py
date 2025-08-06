import flet as ft

# Define the main function for the app
def main(page: ft.Page):
    page.title = "To-Do List"
    page.window_width = 400
    page.window_height = 600
    page.scroll = "auto"

    tasks = []

    # Create a container to hold the tasks
    task_column = ft.Column()

    # Function to add a new task
    def add_task(e):
        task_text = task_input.value.strip()
        if task_text:
            task = ft.Checkbox(label=task_text)
            tasks.append(task)
            task_column.controls.append(task)
            task_input.value = ""
            page.update()

    # Input field for a new task
    task_input = ft.TextField(label="Enter a task", width=300, on_submit=add_task)

    # Add button
    add_button = ft.ElevatedButton("Add", on_click=add_task)

    # App layout
    page.add(
        ft.Column([
            ft.Text("📝 My To-Do List", size=30, weight="bold"),
            ft.Row([task_input, add_button]),
            task_column
        ])
    )

# Run the app with the main function
ft.app(target=main)
