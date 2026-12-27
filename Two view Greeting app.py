import flet as ft


def main(page: ft.Page):
    page.title = "Two-View Greeting App"
    user_name = ""

    alert_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Name Required"),
        content=ft.Text("Please enter your name before continuing."),
    )

    def close_dialog(e):
        alert_dialog.open = False
        page.update()

    alert_dialog.actions = [
        ft.TextButton("OK", on_click=close_dialog),
    ]

    async def handle_continue(e):
        nonlocal user_name
        entered_value = name_field.value.strip() if name_field.value else ""
        if not entered_value:
            page.show_dialog(alert_dialog)
            page.update()
            return

        user_name = entered_value
        await page.push_route("/greeting")

    async def handle_back(e):
        await page.push_route("/")

    name_field = ft.TextField(
        label="Enter your name",
        width=320,
    )

    def build_home_view() -> ft.View:
        return ft.View(
            route="/",
            controls=[
                ft.Text("Welcome", size=28, weight=ft.FontWeight.BOLD),
                name_field,
                ft.Button("Continue", on_click=handle_continue),
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=16,
        )

    def build_greeting_view() -> ft.View:
        return ft.View(
            route="/greeting",
            controls=[
                ft.Text(
                    f"Hello, {user_name}!",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Button("Back", on_click=handle_back),
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=16,
        )

    def route_change(e):
        page.views.clear()
        if page.route == "/greeting":
            page.views.append(build_greeting_view())
        else:
            page.views.append(build_home_view())
        page.update()

    page.on_route_change = route_change
    page.views.append(build_home_view())
    page.update()


ft.run(main)