import customtkinter as ctk

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Professional Settings Manager")
app.geometry("700x400")

def change_theme(mode):
    ctk.set_appearance_mode(mode)

sidebar = ctk.CTkFrame(app, width=200)
sidebar.pack(side="left", fill="y", padx=10, pady=10)

title = ctk.CTkLabel(sidebar, text="Ustawienia", font=("Arial", 18))
title.pack(pady=10)

theme_label = ctk.CTkLabel(sidebar, text="Motyw aplikacji")
theme_label.pack(pady=5)

theme_menu = ctk.CTkOptionMenu(
    sidebar,
    values=["Light", "Dark"],
    command=change_theme
)
theme_menu.pack(pady=5)

main_frame = ctk.CTkFrame(app)
main_frame.pack(side="right", expand=True, fill="both", padx=10, pady=10)
entry = ctk.CTkEntry(main_frame, placeholder_text="Wpisz tekst...")
entry.pack(pady=10)
checkbox = ctk.CTkCheckBox(main_frame, text="Aktywuj opcję")
checkbox.pack(pady=10)
button = ctk.CTkButton(main_frame, text="Zapisz ustawienia")
button.pack(pady=10)
textbox = ctk.CTkTextbox(main_frame, height=150)
textbox.pack(pady=10, fill="both", expand=True)

textbox.insert("0.0", "Lista danych:\n")
textbox.insert("end", "- Użytkownik: Admin\n")
textbox.insert("end", "- Motyw: System\n")
textbox.insert("end", "- Status: Aktywny\n")

app.mainloop()