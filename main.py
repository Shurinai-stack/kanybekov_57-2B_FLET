import flet as ft 

def main(page: ft.Page):
    page.title = "Моё первое приложение на Flet"
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_text = ft.Text("Hello world")
    
    greeting_history = []
    history_text = ft.Text(value='История приветствий:')

    def change_theme(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT

        page.update()

    def show_history(_):
        history_text.visible = not history_text.visible
        page.update()




    def on_button_click(_):
        name = name_input.value.strip()

        if name:
            greeting_text.value = f"Hello {name}"
            name_input.value = ""

            greeting_history.append(name)
            history_text.value = "История приветствий:\n" + "\n".join(greeting_history)
        else:
            greeting_text.value = "Ошибка! Не ввели имя" 
        
        print(greeting_text.value)
        page.update()

    name_input = ft.TextField(label='Введите имя', on_submit=on_button_click)
    greet_button = ft.ElevatedButton("send", on_click=on_button_click)
    change_theme_button = ft.IconButton(icon = ft.Icons.CHANGE_CIRCLE_SHARP, on_click=change_theme)
    show_history_button = ft.IconButton(icon = ft.Icons.HISTORY, on_click=show_history)



    page.add(greeting_text, name_input, greet_button,change_theme_button, show_history_button, history_text)


ft.app(target=main)