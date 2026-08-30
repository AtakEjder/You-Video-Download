import flet as ft
from ui.app import create_app_ui

def main(page: ft.Page):
    create_app_ui(page)

if __name__ == "__main__":
    ft.run(main)