import re
import time
from tkinter import messagebox
from .commands import RobotActions

class RobotLangInterpreter:
    def __init__(self, canvas):
        self.actions = RobotActions(canvas)

    def execute_command(self, command):
        command = command.strip()
        if not command:
            return

        # Basic commands
        if command.startswith("move forward"):
            self.actions.move_forward()
        elif command.startswith("move backward"):
            self.actions.move_backward()
        elif command.startswith("turn left"):
            self.actions.turn_left()
        elif command.startswith("turn right"):
            self.actions.turn_right()
        elif command.startswith("reset"):
            self.actions.reset()
        elif command.startswith("say"):
            match = re.search(r'"(.*?)"', command)
            if match:
                self.actions.say(match.group(1))
        elif command.startswith("position"):
            messagebox.showinfo("Robot Position", self.actions.position())
        elif command.startswith("repeat"):
            match = re.match(r"repeat\s+(\d+)\s*\[(.*)\]", command)
            if match:
                n = int(match.group(1))
                block = match.group(2)
                for _ in range(n):
                    for cmd in block.split(";"):
                        self.execute_command(cmd.strip())
                        time.sleep(0.2)
            else:
                messagebox.showerror("Syntax Error", "Use: repeat 3 [ move forward; turn left ]")
        else:
            messagebox.showwarning("Unknown Command", f"Invalid: {command}")
