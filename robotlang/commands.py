from tkinter import messagebox

class RobotActions:
    def __init__(self, canvas, grid_size=5, cell_size=80):
        self.canvas = canvas
        self.grid_size = grid_size
        self.cell_size = cell_size
        self.x, self.y = 0, 0
        self.direction = "NORTH"
        self.robot_icon = None
        self.draw_grid()
        self.draw_robot()

    def draw_grid(self):
        self.canvas.delete("all")
        for i in range(self.grid_size + 1):
            self.canvas.create_line(0, i*self.cell_size,
                                    self.grid_size*self.cell_size, i*self.cell_size, fill="#ccc")
            self.canvas.create_line(i*self.cell_size, 0,
                                    i*self.cell_size, self.grid_size*self.cell_size, fill="#ccc")

    def draw_robot(self):
        if self.robot_icon:
            self.canvas.delete(self.robot_icon)
        cx = self.x * self.cell_size + self.cell_size/2
        cy = (self.grid_size - 1 - self.y) * self.cell_size + self.cell_size/2
        self.robot_icon = self.canvas.create_text(cx, cy, text="🤖", font=("Arial", 24))

    def move_forward(self):
        if self.direction == "NORTH" and self.y < self.grid_size - 1:
            self.y += 1
        elif self.direction == "SOUTH" and self.y > 0:
            self.y -= 1
        elif self.direction == "EAST" and self.x < self.grid_size - 1:
            self.x += 1
        elif self.direction == "WEST" and self.x > 0:
            self.x -= 1
        self.draw_robot()

    def move_backward(self):
        if self.direction == "NORTH" and self.y > 0:
            self.y -= 1
        elif self.direction == "SOUTH" and self.y < self.grid_size - 1:
            self.y += 1
        elif self.direction == "EAST" and self.x > 0:
            self.x -= 1
        elif self.direction == "WEST" and self.x < self.grid_size - 1:
            self.x += 1
        self.draw_robot()

    def turn_left(self):
        dirs = ["NORTH", "WEST", "SOUTH", "EAST"]
        self.direction = dirs[(dirs.index(self.direction) + 1) % 4]
        self.draw_robot()

    def turn_right(self):
        dirs = ["NORTH", "EAST", "SOUTH", "WEST"]
        self.direction = dirs[(dirs.index(self.direction) + 1) % 4]
        self.draw_robot()

    def say(self, text):
        messagebox.showinfo("Robot says", text)

    def reset(self):
        self.x, self.y, self.direction = 0, 0, "NORTH"
        self.draw_grid()
        self.draw_robot()

    def position(self):
        return f"📍 ({self.x}, {self.y}) | Facing: {self.direction}"
