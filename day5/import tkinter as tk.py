import tkinter as tk
import random

WIDTH, HEIGHT = 900, 500
GRAVITY = 0.6
MOVE_SPEED = 6
JUMP_FORCE = -12

class Knight:
    def __init__(self, canvas):
        self.canvas = canvas
        self.w, self.h = 40, 60
        self.x, self.y = 100, 300
        self.vx, self.vy = 0, 0
        self.on_ground = False
        self.facing = 1

        self.rect = canvas.create_rectangle(self.x, self.y,
                                            self.x + self.w, self.y + self.h,
                                            fill="#4fa3ff")

    def update(self, platforms, keys):
        self.vx = 0

        if keys.get("Left"):
            self.vx = -MOVE_SPEED
            self.facing = -1
        if keys.get("Right"):
            self.vx = MOVE_SPEED
            self.facing = 1

        if keys.get("Up") and self.on_ground:
            self.vy = JUMP_FORCE

        self.vy += GRAVITY

        self.x += self.vx
        self.y += self.vy

        self.on_ground = False

        for p in platforms:
            px1, py1, px2, py2 = self.canvas.coords(p)
            if (self.x < px2 and self.x + self.w > px1 and
                self.y < py2 and self.y + self.h > py1):

                if self.vy > 0:
                    self.y = py1 - self.h
                    self.vy = 0
                    self.on_ground = True

        if self.y + self.h > HEIGHT:
            self.y = HEIGHT - self.h
            self.vy = 0
            self.on_ground = True

        self.canvas.coords(self.rect, self.x, self.y,
                           self.x + self.w, self.y + self.h)


class Enemy:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.w, self.h = 40, 40
        self.x, self.y = x, y
        self.vx = random.choice([-2, 2])

        self.rect = canvas.create_rectangle(self.x, self.y,
                                            self.x + self.w, self.y + self.h,
                                            fill="#ff4f4f")

    def update(self):
        self.x += self.vx

        if self.x < 0 or self.x + self.w > WIDTH:
            self.vx *= -1

        self.canvas.coords(self.rect, self.x, self.y,
                           self.x + self.w, self.y + self.h)


class Game:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#0b1e0b")
        self.canvas.pack()

        self.keys = {}
        root.bind("<KeyPress>", self.key_down)
        root.bind("<KeyRelease>", self.key_up)

        self.platforms = []
        self.add_platform(0, 450, 900, 500)
        self.add_platform(150, 360, 350, 380)
        self.add_platform(400, 300, 600, 320)
        self.add_platform(650, 240, 850, 260)

        self.goal = self.canvas.create_rectangle(820, 180, 860, 220, fill="gold")

        self.knight = Knight(self.canvas)

        self.enemies = [
            Enemy(self.canvas, 300, 410),
            Enemy(self.canvas, 700, 410)
        ]

        self.loop()

    def add_platform(self, x1, y1, x2, y2):
        p = self.canvas.create_rectangle(x1, y1, x2, y2, fill="#2e5f2e")
        self.platforms.append(p)

    def key_down(self, event):
        if event.keysym == "Left":
            self.keys["Left"] = True
        if event.keysym == "Right":
            self.keys["Right"] = True
        if event.keysym == "Up":
            self.keys["Up"] = True

    def key_up(self, event):
        if event.keysym == "Left":
            self.keys["Left"] = False
        if event.keysym == "Right":
            self.keys["Right"] = False
        if event.keysym == "Up":
            self.keys["Up"] = False

    def loop(self):
        self.knight.update(self.platforms, self.keys)

        for e in self.enemies:
            e.update()

            kx1, ky1, kx2, ky2 = self.canvas.coords(self.knight.rect)
            ex1, ey1, ex2, ey2 = self.canvas.coords(e.rect)

            if (kx1 < ex2 and kx2 > ex1 and ky1 < ey2 and ky2 > ey1):
                self.canvas.create_text(WIDTH//2, HEIGHT//2,
                                        text="YOU WERE DEFEATED",
                                        fill="white", font=("Arial", 32))
                return

        gx1, gy1, gx2, gy2 = self.canvas.coords(self.goal)
        kx1, ky1, kx2, ky2 = self.canvas.coords(self.knight.rect)

        if (kx1 < gx2 and kx2 > gx1 and ky1 < gy2 and ky2 > gy1):
            self.canvas.create_text(WIDTH//2, HEIGHT//2,
                                    text="YOU WIN!",
                                    fill="white", font=("Arial", 32))
            return

        self.root.after(16, self.loop)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Knight of the Jungle — Python Only")
    Game(root)
    root.mainloop()
