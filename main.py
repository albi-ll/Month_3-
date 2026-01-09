# from datetime import date
#  pip install flet[all]
import flet as ft

def main(page: ft.Page):
    text_hello = ft.Text(value="hello world")

    text_button = ft.TextButton("SENT")
    text_elevated = ft.ElevatedButton("SENT")

    page.add(text_hello, text_button, text_elevated)

ft.app(target=main, view=ft.AppView.WEB_BROWSER)

