import tkinter as tk
import threading
import time
from .interpreter import RobotLangInterpreter

class RobotLangGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 RobotLang Interpreter")
        self.root.geometry("600x600")

        self.canvas = tk.Canvas(root, width=400, height=400, bg="white")
        self.canvas.pack(pady=10)

        self.interpreter = RobotLangInterpreter(self.canvas)

        self.input_box = tk.Text(root, height=6, width=60, font=("Consolas", 11))
        self.input_box.pack(pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="▶ Run", bg="#4CAF50", fg="white",
                  command=self.run_code).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="🔁 Reset", bg="#f44336", fg="white",
                  command=self.interpreter.actions.reset).grid(row=0, column=1, padx=5)

        help_text = """
Commands:
 move forward | move backward
 turn left | turn right
 say "Hello" | position | reset
 repeat n [ ... ; ... ]
Example:
 repeat 2 [ move forward; turn right ]
        """
        tk.Label(root, text=help_text, font=("Consolas", 9), justify="left", fg="#555").pack()

    def run_code(self):
        code = self.input_box.get("1.0", "end").strip()
        commands = code.split("\n")
        thread = threading.Thread(target=self.run_thread, args=(commands,))
        thread.start()

    def run_thread(self, commands):
        for cmd in commands:
            self.interpreter.execute_command(cmd)
            time.sleep(0.4)
