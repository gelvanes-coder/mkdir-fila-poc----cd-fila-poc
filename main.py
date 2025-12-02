import threading
import tkinter as tk
from execute import worker
from gui import FilaGUI

# Iniciar worker
worker_thread = threading.Thread(target=worker, daemon=True)
worker_thread.start()

# Iniciar GUI
root = tk.Tk()
app = FilaGUI(root)
root.mainloop()
