import tkinter as tk
import random

WIDTH = 600
HEIGHT = 500

beats = {"papier" : "kamień", "nożyce" : "papier", "kamień" : "nożyce"}

class Game(tk.Tk):
    def __init__(self):

        # wyniki
        self.computer_score = 0
        self.player_score = 0
        self.draw_score = 0

        # ustawienia okna
        super().__init__()
        self.title("Papier, kamień, nożyce")
        self.geometry(str(WIDTH) + "x" + str(HEIGHT))
        self.resizable(False, False)

        # ruchy
        self.choices = ["papier", "kamień", "nożyce"]

        # zawartosc okna
        tk.Label(self, text="Wybierz swój ruch:", font=("Arial", 14)).pack(pady=10)

        # przyciski do wyboru ruchu
        buttons = tk.Frame(self)
        buttons.pack(pady=10)
        for choice in self.choices:
            tk.Button(buttons, text=choice.capitalize(), width=10, command=lambda c=choice: self.play(c)).pack(side="left", padx=5)

        # wyniki
        self.result_label = tk.Label(self, text="", font=("Arial", 12))
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(self, text="", font=("Arial", 11))
        self.score_label.pack(pady=5)
        self.update_score()

        # obrazki do ruchu
        self.images = {
            "papier": tk.PhotoImage(file="papier1.png"),
            "kamień": tk.PhotoImage(file="kamien1.png"),
            "nożyce": tk.PhotoImage(file="nozyce1.png"),
            "znak_zapytania": tk.PhotoImage(file="znak_zapytania1.png")
        }

        moves_frame = tk.Frame(self)
        moves_frame.pack(pady=10)


        # kolumna gracz
        self.player_text = tk.Label(moves_frame, text="Gracz:\n", font=("Arial", 12))
        self.player_text.grid(row=0, column=0, padx=30)
        self.player_img = tk.Label(moves_frame)
        self.player_img.grid(row=1, column=0, padx=30)

        # kolumna komputer
        self.computer_text = tk.Label(moves_frame, text="Komputer:\n", font=("Arial", 12))
        self.computer_text.grid(row=0, column=1, padx=30)
        self.computer_img = tk.Label(moves_frame)
        self.computer_img.grid(row=1, column=1, padx=30)

        self.player_img.config(image=self.images["znak_zapytania"])
        self.computer_img.config(image=self.images["znak_zapytania"])

        # przyski resetu
        tk.Button(self, text="Reset wyniku", command=lambda: self.reset_score()).pack(pady=10)

    def play(self, player):
        computer = random.choice(self.choices)
        if player == computer:
            self.draw_score += 1
            result = "Remis!"
            color = "gray"
        elif beats[player] == computer:
            self.player_score += 1
            result = "Zwycięstwo!"
            color = "green"
        else:
            self.computer_score += 1
            result = "Porażka!"
            color = "red"

        self.player_text.config(text=f"Gracz: {player}\n")
        self.player_img.config(image=self.images[player])
        self.computer_text.config(text=f"Komputer: {computer}\n")
        self.computer_img.config(image=self.images[computer])

        self.result_label.config(text=result, fg=color)
        self.update_score()

    def update_score(self):
        self.score_label.config(text=f"Gracz: {self.player_score}  Komputer: {self.computer_score}  Remisy: {self.draw_score}")

    def reset_score(self):
        self.draw_score = 0
        self.player_score = 0
        self.computer_score = 0
        self.update_score()

        self.result_label.config(text="")
        self.player_img.config(image=self.images["znak_zapytania"])
        self.computer_img.config(image=self.images["znak_zapytania"])


if __name__ == "__main__":
    game = Game()
    game.mainloop()