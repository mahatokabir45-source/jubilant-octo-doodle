import tkinter as tk
import random
import math
from tkinter import messagebox

# =========================
# WINDOW
# =========================

root = tk.Tk()
root.title("Special Surprise")
root.geometry("1000x650")
root.configure(bg="black")

canvas = tk.Canvas(
    root,
    width=1000,
    height=650,
    bg="black",
    highlightthickness=0
)

canvas.pack(fill="both", expand=True)

# =========================
# STARS
# =========================

stars = []

for _ in range(120):

    x = random.randint(0, 1000)
    y = random.randint(0, 650)
    size = random.randint(1, 4)

    star = canvas.create_oval(
        x,
        y,
        x + size,
        y + size,
        fill="white",
        outline=""
    )

    stars.append((star, random.uniform(0.5, 2)))

# =========================
# HEARTS
# =========================

hearts = []

for _ in range(25):

    x = random.randint(50, 950)
    y = random.randint(50, 650)

    heart = canvas.create_text(
        x,
        y,
        text="❤",
        fill=random.choice(["red", "pink", "magenta"]),
        font=("Arial", random.randint(18, 35), "bold")
    )

    hearts.append(heart)

# =========================
# MAIN TEXT
# =========================

main_text = canvas.create_text(
    500,
    250,
    text="Binu Thami",
    fill="cyan",
    font=("Helvetica", 42, "bold")
)

sub_text = canvas.create_text(
    500,
    330,
    text="You Are Awesome ✨",
    fill="white",
    font=("Helvetica", 24, "bold")
)

quote = canvas.create_text(
    500,
    400,
    text="Made With Python By Kabir",
    fill="gold",
    font=("Consolas", 18, "bold")
)

# =========================
# BUTTON
# =========================

def clicked():

    messagebox.showinfo(
        "Secret Message",
        "Python + Creativity = Unlimited Power 🚀"
    )

button = tk.Button(
    root,
    text="CLICK ME",
    command=clicked,
    bg="cyan",
    fg="black",
    font=("Arial", 18, "bold"),
    padx=20,
    pady=10,
    relief="ridge",
    bd=5
)

canvas.create_window(500, 520, window=button)

# =========================
# ANIMATION
# =========================

angle = 0

def animate():

    global angle

    angle += 0.05

    # Moving stars
    for star, speed in stars:

        canvas.move(star, 0, speed)

        x1, y1, x2, y2 = canvas.coords(star)

        if y1 > 650:

            new_x = random.randint(0, 1000)

            canvas.coords(
                star,
                new_x,
                0,
                new_x + 3,
                3
            )

    # Floating hearts
    for i, heart in enumerate(hearts):

        x = 500 + math.sin(angle + i) * 350
        y = 300 + math.cos(angle + i * 0.5) * 180

        canvas.coords(heart, x, y)

    # Glowing title
    colors = ["cyan", "magenta", "blue", "purple", "white"]

    canvas.itemconfig(
        main_text,
        fill=random.choice(colors)
    )

    root.after(50, animate)

# =========================
# START
# =========================

animate()

root.mainloop()