
import tkinter as tk
from tkinter import messagebox

def check_winner():
    global winner

    combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combo in combinations:
        if (buttons[combo[0]]["text"] ==
            buttons[combo[1]]["text"] ==
            buttons[combo[2]]["text"] != ""):

            winner = True

            for i in combo:
                buttons[i].config(bg="green")

            messagebox.showinfo(
                "Tic-Tac-Toe",
                f"Player {buttons[combo[0]]['text']} wins!"
            )
            return True

    # Check for draw
    if all(button["text"] != "" for button in buttons):
        winner = True
        messagebox.showinfo("Tic-Tac-Toe", "It's a Draw!")
        return True

    return False


def button_click(index):
    global current_player

    if buttons[index]["text"] == "" and not winner:

        buttons[index]["text"] = current_player

        if check_winner():
            label.config(text="Game Over!")
            return

        toggle_player()


def toggle_player():
    global current_player

    current_player = "X" if current_player == "O" else "O"

    label.config(text=f"Player {current_player}'s turn")


# Main window
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("400x450")

buttons = []

current_player = "X"
winner = False

# Create 9 buttons
for i in range(9):
    button = tk.Button(
        root,
        text="",
        font=("Arial", 25),
        width=6,
        height=2,
        command=lambda i=i: button_click(i)
    )

    button.grid(row=i // 3, column=i % 3)
    buttons.append(button)

# Player turn label
label = tk.Label(
    root,
    text=f"Player {current_player}'s turn",
    font=("Arial", 16)
)

label.grid(row=3, column=0, columnspan=3, pady=15)

root.mainloop()
