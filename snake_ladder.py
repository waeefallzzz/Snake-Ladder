import tkinter as tk
import random

# board settings
SIZE = 60  # size of each square

# snakes and ladders (start: end)
snakes = {99: 41, 89: 53, 76: 58, 66: 45, 54: 31, 43: 18, 40: 3, 27: 7}
ladders = {4: 25, 13: 46, 33: 49, 42: 63, 50: 69, 62: 81, 74: 92}

# players
colors = ["red", "blue"]
positions = [0, 0]
turn = 0
game_over = False

window = tk.Tk()
window.title("Snake and Ladder")

canvas = tk.Canvas(window, width=600, height=600)
canvas.pack()

info = tk.Label(window, text="Player 1's turn", font=("Arial", 14))
info.pack()

dice_label = tk.Label(window, text="Dice: -", font=("Arial", 14))
dice_label.pack()


def get_xy(square):
    # get the center of a square (1 to 100)
    row = (square - 1) // 10
    col = (square - 1) % 10
    if row % 2 == 1:
        col = 9 - col
    x = col * SIZE + SIZE / 2
    y = (9 - row) * SIZE + SIZE / 2
    return x, y


def draw_board():
    for square in range(1, 101):
        x, y = get_xy(square)
        color = "white"
        if square in snakes:
            color = "pink"
        elif square in ladders:
            color = "lightgreen"
        canvas.create_rectangle(x - 30, y - 30, x + 30, y + 30, fill=color)
        canvas.create_text(x, y, text=str(square))

    # draw ladders as green lines
    for start in ladders:
        x1, y1 = get_xy(start)
        x2, y2 = get_xy(ladders[start])
        canvas.create_line(x1, y1, x2, y2, fill="green", width=4)

    # draw snakes as red lines
    for start in snakes:
        x1, y1 = get_xy(start)
        x2, y2 = get_xy(snakes[start])
        canvas.create_line(x1, y1, x2, y2, fill="red", width=4)


def draw_players():
    canvas.delete("player")
    for i in range(2):
        if positions[i] == 0:
            x = 20 + i * 20
            y = 590
        else:
            x, y = get_xy(positions[i])
            x = x - 10 + i * 20
        canvas.create_oval(x - 8, y - 8, x + 8, y + 8, fill=colors[i], tags="player")


def roll_dice():
    global turn, game_over

    if game_over:
        return

    dice = random.randint(1, 6)
    dice_label.config(text="Dice: " + str(dice))

    # move player
    new_pos = positions[turn] + dice
    if new_pos <= 100:
        positions[turn] = new_pos

    # check snake or ladder
    if positions[turn] in snakes:
        positions[turn] = snakes[positions[turn]]
    elif positions[turn] in ladders:
        positions[turn] = ladders[positions[turn]]

    draw_players()

    # check win
    if positions[turn] == 100:
        info.config(text="Player " + str(turn + 1) + " wins!")
        game_over = True
        return

    # next turn
    turn = 1 - turn
    info.config(text="Player " + str(turn + 1) + "'s turn")


def new_game():
    global turn, game_over
    positions[0] = 0
    positions[1] = 0
    turn = 0
    game_over = False
    info.config(text="Player 1's turn")
    dice_label.config(text="Dice: -")
    draw_players()


roll_button = tk.Button(window, text="Roll Dice", command=roll_dice)
roll_button.pack(side="left", padx=20, pady=10)

new_button = tk.Button(window, text="New Game", command=new_game)
new_button.pack(side="right", padx=20, pady=10)

draw_board()
draw_players()
window.mainloop()