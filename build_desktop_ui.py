import os


content = r'''
import tkinter as tk

from tkinter import scrolledtext

from full_runtime import FullRuntime


class PeacockStudioUI:

    def __init__(self):

        self.runtime = FullRuntime()

        self.root = tk.Tk()

        self.root.title(
            "Peacock AI Studio"
        )

        self.root.geometry(
            "1200x800"
        )

        self.build_ui()

    def build_ui(self):

        # =========================
        # Top Bar
        # =========================

        top = tk.Frame(
            self.root,
            height=50
        )

        top.pack(
            fill="x"
        )

        title = tk.Label(

            top,

            text="🦚 Peacock AI Studio",

            font=("Arial", 20)
        )

        title.pack(
            pady=10
        )

        # =========================
        # Main Layout
        # =========================

        main = tk.Frame(
            self.root
        )

        main.pack(
            fill="both",
            expand=True
        )

        # =========================
        # Sidebar
        # =========================

        sidebar = tk.Frame(
            main,
            width=250,
            bg="#222"
        )

        sidebar.pack(
            side="left",
            fill="y"
        )

        buttons = [

            "Generate App",

            "Generate Website",

            "Generate Android",

            "Build Project",

            "Export PDF",

            "Export Word",

            "Export PPT"
        ]

        for text in buttons:

            btn = tk.Button(

                sidebar,

                text=text,

                height=2
            )

            btn.pack(

                fill="x",

                padx=10,

                pady=5
            )

        # =========================
        # Center
        # =========================

        center = tk.Frame(
            main
        )

        center.pack(
            side="left",
            fill="both",
            expand=True
        )

        # =========================
        # Prompt Input
        # =========================

        self.prompt = tk.Text(

            center,

            height=6,

            font=("Arial", 12)
        )

        self.prompt.pack(

            fill="x",

            padx=10,

            pady=10
        )

        # =========================
        # Run Button
        # =========================

        run_btn = tk.Button(

            center,

            text="🚀 Run Runtime",

            height=2,

            command=self.run_runtime
        )

        run_btn.pack(
            pady=5
        )

        # =========================
        # Console
        # =========================

        self.console = scrolledtext.ScrolledText(

            center,

            font=("Consolas", 11)
        )

        self.console.pack(

            fill="both",

            expand=True,

            padx=10,

            pady=10
        )

    def log(
        self,
        text
    ):

        self.console.insert(
            tk.END,
            text + "\\n"
        )

        self.console.see(
            tk.END
        )

    def run_runtime(self):

        user_input = self.prompt.get(

            "1.0",

            tk.END
        ).strip()

        self.log(

            f"\\n🔥 User Request:\\n{user_input}\\n"
        )

        try:

            self.runtime.run(
                user_input
            )

            self.log(
                "\\n✅ Runtime Completed"
            )

        except Exception as e:

            self.log(
                f"\\n❌ Error:\\n{str(e)}"
            )

    def start(self):

        self.root.mainloop()


if __name__ == "__main__":

    app = PeacockStudioUI()

    app.start()
'''


with open(
    "peacock_studio.py",
    "w",
    encoding="utf-8"
) as f:

    f.write(content)


print("✅ Desktop UI Built")