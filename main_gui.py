import threading
import tkinter as tk
from tkinter import scrolledtext

# These lines expect files named eliza.py and LLM.py to be in the same folder
try:
    from eliza import get_eliza_response
    from LLM import get_llm_response
except ImportError:
    def get_eliza_response(t): return "Error: eliza.py not found"
    def get_llm_response(t): return "Error: LLM.py not found"

class ChatComparisonGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Past vs Present AI - ELIZA vs LLM")
        self.root.geometry("1200x700")
        self.root.configure(bg="#0f172a")
        self.build_ui()

    def build_ui(self):
        title = tk.Label(self.root, text="AI Comparison Lab: ELIZA vs LLM", font=("Segoe UI", 22, "bold"), fg="white", bg="#0f172a")
        title.pack(pady=(15, 5))
        
        top_frame = tk.Frame(self.root, bg="#0f172a")
        top_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # ELIZA Column
        self.eliza_frame = tk.Frame(top_frame, bg="#1e293b")
        self.eliza_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        tk.Label(self.eliza_frame, text="ELIZA (Past AI)", font=("Segoe UI", 16, "bold"), fg="#f8fafc", bg="#1e293b").pack(pady=10)
        self.eliza_chat = scrolledtext.ScrolledText(self.eliza_frame, wrap=tk.WORD, font=("Consolas", 11), bg="#0b1220", fg="#e2e8f0")
        self.eliza_chat.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        # LLM Column
        self.llm_frame = tk.Frame(top_frame, bg="#1e293b")
        self.llm_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))
        tk.Label(self.llm_frame, text="LLM (Present AI)", font=("Segoe UI", 16, "bold"), fg="#f8fafc", bg="#1e293b").pack(pady=10)
        self.llm_chat = scrolledtext.ScrolledText(self.llm_frame, wrap=tk.WORD, font=("Consolas", 11), bg="#0b1220", fg="#e2e8f0")
        self.llm_chat.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        # Input Area
        bottom_frame = tk.Frame(self.root, bg="#0f172a")
        bottom_frame.pack(fill="x", padx=20, pady=(0, 20))
        self.input_box = tk.Entry(bottom_frame, font=("Segoe UI", 13), bg="#1e293b", fg="white", insertbackground="white")
        self.input_box.pack(side="left", fill="x", expand=True, ipady=10, padx=(0, 10))
        self.input_box.bind("<Return>", self.send_message)
        
        tk.Button(bottom_frame, text="Compare", font=("Segoe UI", 12, "bold"), bg="#2563eb", fg="white", command=self.send_message).pack(side="left")

    def append_text(self, widget, text):
        widget.insert(tk.END, text + "\n\n")
        widget.see(tk.END)

    def send_message(self, event=None):
        user_text = self.input_box.get().strip()
        if not user_text: return
        self.input_box.delete(0, tk.END)

        self.append_text(self.eliza_chat, f"You: {user_text}")
        self.append_text(self.llm_chat, f"You: {user_text}")

        # ELIZA response
        self.append_text(self.eliza_chat, f"ELIZA: {get_eliza_response(user_text)}")

        # LLM response (Threaded to avoid freezing)
        self.append_text(self.llm_chat, "LLM: Thinking...")
        threading.Thread(target=self.run_llm, args=(user_text,), daemon=True).start()

    def run_llm(self, user_text):
        reply = get_llm_response(user_text)
        self.root.after(0, lambda: self.append_text(self.llm_chat, f"LLM: {reply}"))

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatComparisonGUI(root)
    root.mainloop()