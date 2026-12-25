import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Silang, Bulat")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f5f5")

        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        self.buttons = []

        tk.Label(
            root, text="Silang, Bulat", font=("Arial", 20, "bold"),
            bg="#f5f5f5", fg="#222222"
        ).pack(pady=(20, 4))

        self.status = tk.Label(
            root, text="Giliran X", font=("Arial", 12),
            bg="#f5f5f5", fg="#555555"
        )
        self.status.pack(pady=(0, 14))

        board_frame = tk.Frame(root, bg="#f5f5f5")
        board_frame.pack(padx=18)

        for i in range(9):
            button = tk.Button(
                board_frame, text="", font=("Arial", 28, "bold"),
                width=4, height=2, bg="white", fg="#222222",
                activebackground="#eaeaea", relief="flat",
                command=lambda index=i: self.play(index)
            )
            button.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            self.buttons.append(button)

        tk.Button(
            root, text="Main Lagi", font=("Arial", 11, "bold"),
            bg="#222222", fg="white", activebackground="#444444",
            activeforeground="white", relief="flat",
            padx=18, pady=9, command=self.reset
        ).pack(pady=18)

        tk.Label(
            root, text="Dua pemain • X mulai duluan",
            font=("Arial", 9), bg="#f5f5f5", fg="#888888"
        ).pack(pady=(0, 14))

    def play(self, index):
        if self.game_over or self.board[index]:
            return

        self.board[index] = self.current_player
        self.buttons[index].config(
            text=self.current_player,
            fg="#2563eb" if self.current_player == "X" else "#e05a47",
            disabledforeground="#222222",
            state="disabled"
        )

        winner = self.get_winner()
        if winner:
            self.status.config(text=f"{winner} menang!")
            self.game_over = True
            self.highlight_winner()
            return

        if all(self.board):
            self.status.config(text=" seimbang!")
            self.game_over = True
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self.status.config(text=f"Giliran {self.current_player}")

    def get_winner(self):
        lines = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for a, b, c in lines:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return None

    def highlight_winner(self):
        lines = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for line in lines:
            a, b, c = line
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                for index in line:
                    self.buttons[index].config(bg="#d9f4df")
                break

    def reset(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        self.status.config(text="Giliran X")
        for button in self.buttons:
            button.config(text="", state="normal", bg="white", fg="#222222")

if __name__ == "__main__":
    window = tk.Tk()
    TicTacToe(window)
    window.mainloop()
