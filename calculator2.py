import customtkinter as ctk

window = ctk.CTk()
window.title("Calculator")
window.configure(fg_color="#1E293B")

display = ctk.CTkLabel(window, text="0", font=("Arial", 48),
                       text_color="white", anchor="e")
display.pack(fill="x", padx=25, pady=20)

frame = ctk.CTkFrame(window, fg_color="transparent")
frame.pack(padx=15, pady=(0, 15))

def press(key):
    current = display.cget("text")
    if current == "Error":
        current = "0"

    try:
        if key == "AC":
            new = "0"
        elif key == "=":
            new = round(eval(current), 10)
        elif key == "+/-":
            new = round(-eval(current), 10)
        elif key == "%":
            new = round(eval(current) / 100, 10)
        elif current == "0" and key in "123456789":
            new = key
        else:
            new = current + key
    except Exception:
        new = "Error"

    display.configure(text=str(new))
buttons = [
    "AC", "+/-", "%", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "-",
    "1", "2", "3", "+",
    "0", ".", "="
]

position = 0
for text in buttons:
    if text in ["/", "*", "-", "+", "="]:
        color = "orange"
    else:
        color = "white"
    span = 2 if text == "0" else 1

    button = ctk.CTkButton(frame, text=text, width=65, height=65,
                           corner_radius=18, font=("Arial", 22),
                           fg_color="#334155", hover_color="#475569",
                           text_color=color, command=lambda t=text: press(t))
    button.grid(row=position // 4, column=position % 4,
                columnspan=span, sticky="ew", padx=6, pady=6)
    position += span

window.mainloop()