import sys, os, subprocess
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt

APP_NAME = "PeacockAI Studio"
WORKSPACE = os.path.abspath("workspace")
os.makedirs(WORKSPACE, exist_ok=True)

# ===== AI =====
def run_ai(prompt):
    if "مين عملك" in prompt or "مين صنعك" in prompt:
        return "أنا نموذج لغوي ضخم 🦚 من تطوير فريق شركة PeacockAI بقيادة مصطفى أحمد فرغلي."
    try:
        import ollama
        res = ollama.chat(
            model="gemma:7b",
            messages=[{"role": "user", "content": prompt}]
        )
        return res["message"]["content"]
    except Exception as e:
        return f"⚠️ {e}"

# ===== Editor =====
class Editor(QTextEdit):
    def __init__(self, path=None):
        super().__init__()
        self.path = path

    def load(self, path):
        with open(path, "r", encoding="utf-8") as f:
            self.setPlainText(f.read())
        self.path = path

    def save(self):
        if not self.path: return
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(self.toPlainText())

# ===== Main IDE =====
class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.resize(1200, 800)

        splitter = QSplitter()

        # ===== Explorer =====
        self.model = QFileSystemModel()
        self.model.setRootPath(WORKSPACE)

        self.tree = QTreeView()
        self.tree.setModel(self.model)
        self.tree.setRootIndex(self.model.index(WORKSPACE))
        self.tree.doubleClicked.connect(self.open_file)

        splitter.addWidget(self.tree)

        # ===== Right Side =====
        right = QWidget()
        layout = QVBoxLayout()

        # Tabs
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Output
        self.output = QTextEdit()
        self.output.setFixedHeight(150)
        layout.addWidget(self.output)

        # AI Chat
        chat_layout = QHBoxLayout()
        self.chat_input = QLineEdit()
        self.chat_btn = QPushButton("🤖")
        self.chat_btn.clicked.connect(self.ask_ai)
        chat_layout.addWidget(self.chat_input)
        chat_layout.addWidget(self.chat_btn)
        layout.addLayout(chat_layout)

        # Buttons
        btns = QHBoxLayout()

        b1 = QPushButton("New")
        b1.clicked.connect(self.new_file)

        b2 = QPushButton("Save")
        b2.clicked.connect(self.save_file)

        b3 = QPushButton("Run ▶")
        b3.clicked.connect(self.run_code)

        b4 = QPushButton("➕")
        b4.clicked.connect(self.menu)

        btns.addWidget(b1)
        btns.addWidget(b2)
        btns.addWidget(b3)
        btns.addWidget(b4)

        layout.addLayout(btns)

        right.setLayout(layout)
        splitter.addWidget(right)

        self.setCentralWidget(splitter)

    # ===== Functions =====
    def open_file(self, index):
        path = self.model.filePath(index)
        if os.path.isdir(path): return

        ed = Editor(path)
        ed.load(path)

        self.tabs.addTab(ed, os.path.basename(path))

    def new_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "New File", WORKSPACE)
        if path:
            open(path, "w").close()
            self.open_file(self.model.index(path))

    def save_file(self):
        ed = self.tabs.currentWidget()
        if ed: ed.save()

    def run_code(self):
        ed = self.tabs.currentWidget()
        if not ed: return

        ed.save()
        try:
            r = subprocess.run(
                ["python", ed.path],
                capture_output=True,
                text=True
            )
            self.output.setPlainText(r.stdout or r.stderr)
        except Exception as e:
            self.output.setPlainText(str(e))

    def ask_ai(self):
        text = self.chat_input.text()
        if not text: return

        reply = run_ai(text)

        ed = self.tabs.currentWidget()
        if ed:
            ed.setPlainText(reply)

        self.output.append("🤖 " + reply)

    def menu(self):
        m = QMenu()

        m.addAction("🌐 موقع", lambda: self.ask_ai_custom("اعمل موقع كامل"))
        m.addAction("🎮 لعبة", lambda: self.ask_ai_custom("اعمل لعبة"))
        m.addAction("📱 اندرويد", lambda: self.ask_ai_custom("اعمل تطبيق اندرويد"))
        m.addAction("💻 ديسك توب", lambda: self.ask_ai_custom("اعمل برنامج ديسك توب"))

        m.exec(self.mapToGlobal(self.rect().center()))

    def ask_ai_custom(self, prompt):
        reply = run_ai(prompt)
        ed = self.tabs.currentWidget()
        if ed:
            ed.setPlainText(reply)

# ===== Run =====
if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = App()
    w.show()
    sys.exit(app.exec())