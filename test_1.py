import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Мое первое приложение!"
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_history = []

    text_hello = ft.Text(value="Hello world")
    greeting_text = ft.Text("История приветствий:")

    name_input = ft.TextField(label="Введите имя", expand=True)

    def update_history(filtered=None):
        if filtered is None:
            data = greeting_history
        else:
            data = filtered

        data_to_show = data[-5:]

        greeting_text.value = "История приветствий:\n" + "\n".join(
            f"{item['name']} — {item['time'].strftime('%H:%M:%S')}"
            for item in data_to_show
        )
        page.update()

    def on_button_click(e):
        name = name_input.value.strip()

        if name:
            now = datetime.now()
            greeting_history.append({"name": name, "time": now})

            text_hello.value = f"Hello {name}"
            text_hello.color = None
            name_input.value = ""

            update_history()  
        else:
            text_hello.value = "Введите корректное имя"
            text_hello.color = ft.Colors.RED
            page.update()

    def show_morning(e):
        morning = [item for item in greeting_history if item["time"].hour < 12]
        update_history(morning)


    def show_evening(e):
        evening = [item for item in greeting_history if item["time"].hour >= 12]
        update_history(evening)

    def clear_history(e):
        greeting_history.clear()
        greeting_text.value = "История приветствий:"
        page.update()

    send_button = ft.ElevatedButton("SEND", icon=ft.Icons.SEND, on_click=on_button_click)
    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)
    morning_button = ft.ElevatedButton("Утренние", on_click=show_morning)
    evening_button = ft.ElevatedButton("Вечерние", on_click=show_evening)

    main_row = ft.Row([name_input, send_button, clear_button])
    filter_row = ft.Row([morning_button, evening_button])
    text_row = ft.Row([text_hello], alignment=ft.MainAxisAlignment.CENTER)

    page.add(text_row, main_row, filter_row, greeting_text)

ft.app(target=main)
