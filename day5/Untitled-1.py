
import tkinter as tk

WIDTH, HEIGHT = 800, 450
GRAVITY = 0.5
MOVE_SPEED = 5
JUMP_FORCE = -10

class Player:
    def __init__(self, canvas):
        self.canvas = canvas
        self.w, self.h = 30, 50
        self.x, self.y = 100, 300
        self.vx, self.vy = 0, 0
        self.on_ground = False
        self.rect = canvas.create_rectangle(self.x, self.y,
                                            self.x + self.w, self.y + self.h,
                                            fill="deepskyblue")

    def update(self, platforms, keys):
        self.vx = 0
        if keys.get("Left"):
            self.vx = -MOVE_SPEED
        if keys.get("Right"):
            self.vx = MOVE_SPEED

        if keys.get("Up") and self.on_ground:
            self.vy = JUMP_FORCE

        self.vy += GRAVITY

        self.x += self.vx
        self.y += self.vy

        self.on_ground = False

        for p in platforms:
            px1, py1, px2, py2 = self.canvas.coords(p)
            # Simple AABB
            if (self.x < px2 and self.x + self.w > px1 and
                self.y < py2 and self.y + self.h > py1):
                # Coming from above
                if self.vy > 0 and self.y + self.h <= py2 + 20:
                    self.y = py1 - self.h
                    self.vy = 0
                    self.on_ground = True

        # Bounds
        if self.y + self.h > HEIGHT:
            self.y = HEIGHT - self.h
            self.vy = 0
            self.on_ground = True

        self.canvas.coords(self.rect, self.x, self.y,
                           self.x + self.w, self.y + self.h)


class Game:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.keys = {}

        root.bind("<KeyPress>", self.on_key_press)
        root.bind("<KeyRelease>", self.on_key_release)

        # Platforms
        self.platforms = []
        self.add_platform(0, 400, 800, 450)
        self.add_platform(150, 320, 300, 340)
        self.add_platform(350, 260, 500, 280)
        self.add_platform(550, 200, 700, 220)

        # Goal
        self.goal = self.canvas.create_rectangle(740, 150, 780, 190, fill="gold")

        self.player = Player(self.canvas)

        self.loop()

    def add_platform(self, x1, y1, x2, y2):
        p = self.canvas.create_rectangle(x1, y1, x2, y2, fill="gray")
        self.platforms.append(p)

    def on_key_press(self, event):
        if event.keysym == "Left":
            self.keys["Left"] = True
        if event.keysym == "Right":
            self.keys["Right"] = True
        if event.keysym == "Up":
            self.keys["Up"] = True

    def on_key_release(self, event):
        if event.keysym == "Left":
            self.keys["Left"] = False
        if event.keysym == "Right":
            self.keys["Right"] = False
        if event.keysym == "Up":
            self.keys["Up"] = False

    def loop(self):
        self.player.update(self.platforms, self.keys)

        # Check goal
        gx1, gy1, gx2, gy2 = self.canvas.coords(self.goal)
        px1, py1, px2, py2 = self.canvas.coords(self.player.rect)
        if (px1 < gx2 and px2 > gx1 and py1 < gy2 and py2 > gy1):
            self.canvas.create_text(WIDTH//2, HEIGHT//2,
                                    text="YOU WIN!",
                                    fill="white",
                                    font=("Arial", 32))
        else:
            self.root.after(16, self.loop)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Python-Only Parkour")
    Game(root)
    root.mainloop()
