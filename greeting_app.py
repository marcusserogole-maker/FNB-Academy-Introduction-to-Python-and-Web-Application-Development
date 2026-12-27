from importlib import import_module

try:
    ft = import_module("flet")
except ModuleNotFoundError as exc:
    if exc.name != "flet":
        raise
    raise ModuleNotFoundError(
        "Flet is not installed. Install it with: python -m pip install flet"
    ) from exc

def main(page: ft.Page):
    page.title = "Greeting App"

    name_input = ft.TextField(
        label="Your Name",
        hint_text="Enter your name",
        width=300,
    )

    greeting_text = ft.Text(
        value="",
        size=20,
    )

    def greet_user(e):
        entered_name = (name_input.value or "").strip()
        if entered_name:
            greeting_text.value = f"Hello, {entered_name}!"
        else:
            greeting_text.value = "Hello, friend!"
        page.update()

    greet_button = ft.ElevatedButton(
        text="Greet Me",
        on_click=greet_user,
    )

    layout = ft.Column(
        controls=[
            name_input,
            greet_button,
            greeting_text,
        ],
        spacing=15,
    )

    page.add(layout)


if __name__ == "__main__":
    ft.app(target=main) 