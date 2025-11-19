"""
croo_magnet_funnel_fixed.py
Fully working PowerMagnetProgram — Master Art of Binanme
Includes embedded 💫 Magnet Funnel, Dashboard, Visualizer, Chat, and PowerMagnet tools.
"""

import os
import sys
import random
import math
import time
import webbrowser
import threading
from datetime import datetime
import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog, simpledialog

# Try to use customtkinter for nicer look if available; otherwise use plain tkinter
try:
    import customtkinter as ctk
    USE_CTK = True
except Exception:
    ctk = None
    USE_CTK = False

if USE_CTK:
    try:
        ctk.set_appearance_mode("system")
        ctk.set_default_color_theme("dark-blue")
    except Exception:
        pass

PRIMARY_BG = "#0d1b2a"
CARD_BG = "#1b263b"
ACCENT = "#00d4ff"
TEXT = "#e6f7ff"

RESPONSES_DIR = "responses"
RESPONSES_FILE = os.path.join(RESPONSES_DIR, "responses.txt")

def init_response_files():
    os.makedirs(RESPONSES_DIR, exist_ok=True)
    if not os.path.exists(RESPONSES_FILE):
        with open(RESPONSES_FILE, "w", encoding="utf-8") as f:
            f.write("### PowerMagnetProgram Funnel Responses ###\n\n")

def save_to_file(key, value):
    try:
        with open(RESPONSES_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] {key}: {value}\n")
    except Exception as e:
        print("Save error:", e)

def text_to_binary(text):
    return " ".join(f"{b:08b}" for b in text.encode("utf-8"))

def binary_to_text(binary_str):
    s = binary_str.strip().replace("\n", " ").replace("\t", " ")
    tokens = [t for t in s.split(" ") if t != ""]
    if all(all(ch in "01" for ch in t) and len(t) == 8 for t in tokens):
        bytes_data = [int(t, 2) for t in tokens]
    else:
        s = "".join(ch for ch in s if ch in "01")
        if len(s) % 8 != 0:
            raise ValueError("Binary not multiple of 8 bits.")
        bytes_data = [int(s[i:i+8], 2) for i in range(0, len(s), 8)]
    return bytes(bytes_data).decode("utf-8")

def local_brain(prompt):
    p = prompt.lower().strip()
    if p.startswith("encode:"):
        return text_to_binary(prompt[7:].strip())
    if p.startswith("decode:"):
        try:
            return binary_to_text(prompt[7:].strip())
        except Exception as e:
            return f"Decode error: {e}"
    if "binary" in p:
        return "Binary uses 0s and 1s to represent data. Try: Encode: Hello"
    return random.choice([
        "Stay focused. Every bit counts!",
        "Try encoding a message using: Encode: success",
        "Decode binary to understand how computers talk."
    ])

# Dashboard with animated wave
class DashboardFrame(tk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg=PRIMARY_BG, **kwargs)
        title = tk.Label(self, text="⚡ Power Magnet Dashboard ⚡", fg=ACCENT, bg=PRIMARY_BG, font=("Helvetica", 18, "bold"))
        title.pack(pady=12)
        subtitle = tk.Label(self, text="Master Art of Binanme — Control Center", fg=TEXT, bg=PRIMARY_BG, font=("Helvetica", 11))
        subtitle.pack(pady=6)
        self.canvas = tk.Canvas(self, bg=PRIMARY_BG, highlightthickness=0, height=120)
        self.canvas.pack(fill="x", padx=20, pady=12)
        self.phase = 0
        self.animate_wave()

    def animate_wave(self):
        c = self.canvas
        c.delete("all")
        w = c.winfo_width() or 800
        h = c.winfo_height() or 120
        points = []
        for x in range(0, max(200, w), 6):
            y = h/2 + 20 * math.sin((x * 0.02) + (self.phase * 0.12))
            points.append((x, y))
        for i in range(len(points)-1):
            c.create_line(points[i][0], points[i][1], points[i+1][0], points[i+1][1], fill=ACCENT, width=2, smooth=True)
        self.phase += 1
        self.after(60, self.animate_wave)

# Magnet Funnel (embedded)
class MagnetFunnelFrame(tk.Frame):
    INVITE_MESSAGES = [
        "🤝 Great opportunities are better shared! Invite a friend to join PowerMagnetProgram 🚀",
        "🎯 Imagine building tech projects with your friends! Share the program with them!",
        "💡 One invite could change someone's life. Invite a friend today!",
        "🚀 Bring your tribe to PowerMagnetProgram. Build and grow together!",
        "🔥 Who do you know that wants to build an app or website? Tell them now!"
    ]
    THANK_YOU_MESSAGES = [
        "🎉 Thank you for completing the PowerMagnetProgram Funnel!",
        "🙏 Your responses are recorded. Welcome aboard!",
        "🚀 You are now part of the growing PowerMagnet community!"
    ]

    def __init__(self, master, **kwargs):
        super().__init__(master, bg=PRIMARY_BG, **kwargs)
        init_response_files()
        self.responses = {}
        self.stage_index = 0
        self.user_name = None
        self.questions = [
            "What name should the PowerMagnet energy recognize you by?",
            "Where on the planet is your magnetic field centered? 🌍",
            "What energy or desire pulled you toward PowerMagnetProgram?",
            "What magnetic outcomes do you want to attract into your life or business?",
            "What powerful skills, ideas, or energy can you share with the PowerMagnet tribe?",
            "In your view, how can the Value Ladder and Funnel unite to create momentum and flow?",
            "What kind of transformation or feedback have others noticed in you?",
            "Describe your dream customer — the person your energy truly serves.",
            "Where does your ideal audience or client usually gather or connect?",
            "Drop your email so we can magnetically keep in touch. ✉️",
            "What’s the best phone number for energy updates and collaboration? 📞",
            "What’s your main channel for attracting attention or energy flow?",
            "Where online can we explore your world — blog, portfolio, or website? 🌐",
            "What’s your origin story — how did your magnetic journey begin?",
            "What key lessons or magnetic moments shaped your mindset?",
            "What imperfections or lessons remind you that you’re beautifully human? ❤️",
            "What strong beliefs or polarities charge your personality? ⚡",
            "In one powerful sentence — who are you at your magnetic core?",
            "If your life was a movie, what magnetic theme or title would it carry? 🎬"
        ]

        header = tk.Frame(self, bg=CARD_BG)
        header.pack(fill="x", padx=12, pady=(12,6))
        tk.Label(header, text="💫 Magnet Funnel", bg=CARD_BG, fg=ACCENT, font=("Helvetica", 16, "bold")).pack(side="left", padx=8)
        self.progress_label = tk.Label(header, text="", bg=CARD_BG, fg="#9fb6c9", font=("Helvetica", 10))
        self.progress_label.pack(side="right", padx=8)

        self.container = tk.Frame(self, bg=PRIMARY_BG)
        self.container.pack(fill="both", expand=True, padx=12, pady=8)
        self.question_label = tk.Label(self.container, text="", bg=PRIMARY_BG, fg=TEXT, font=("Helvetica", 13), wraplength=820, justify="center")
        self.question_label.pack(pady=(20,8))

        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(self.container, textvariable=self.input_var, font=("Courier New", 12), width=60, justify="center", bg=CARD_BG, fg=TEXT, insertbackground=TEXT)
        self.input_entry.pack(pady=8)

        btn_frame = tk.Frame(self.container, bg=PRIMARY_BG)
        btn_frame.pack(pady=12)
        self.next_btn = tk.Button(btn_frame, text="Next →", command=self.next_stage, bg=CARD_BG, fg=TEXT, padx=12, pady=8)
        self.next_btn.pack(side="left", padx=6)
        self.skip_btn = tk.Button(btn_frame, text="Skip", command=self.skip_stage, bg=CARD_BG, fg="#9fb6c9", padx=12, pady=8)
        self.skip_btn.pack(side="left", padx=6)
        self.summary_btn = tk.Button(btn_frame, text="📋 Summary", command=self.show_summary, bg=CARD_BG, fg=TEXT, padx=12, pady=8)
        self.summary_btn.pack(side="left", padx=6)

        self.reminder_label = tk.Label(self.container, text="", bg=PRIMARY_BG, fg=ACCENT, font=("Helvetica", 10))
        self.reminder_label.pack(pady=6)

        self.show_question()
        threading.Thread(target=self.invite_reminder_loop, daemon=True).start()

    def type_text(self, text, speed=20):
        self.question_label.config(text="")
        def run(i=0):
            if i <= len(text):
                self.question_label.config(text=text[:i])
                self.after(speed, run, i+1)
        run(1)

    def show_question(self):
        total = len(self.questions)
        self.progress_label.config(text=f"Question {self.stage_index+1} of {total}")
        q = self.questions[self.stage_index]
        if self.user_name and "{name}" in q:
            q = q.replace("{name}", self.user_name)
        self.type_text(q)
        self.input_entry.focus_set()

    def next_stage(self):
        ans = self.input_var.get().strip()
        if self.stage_index in (0,1) and not ans:
            messagebox.showwarning("Input required", "Please enter a response to proceed. This helps us personalize your experience.")
            return
        key = self.questions[self.stage_index]
        if ans:
            self.responses[key] = ans
            save_to_file(key, ans)
            if self.stage_index == 0:
                self.user_name = ans.split()[0]
        else:
            self.responses[key] = ""
            save_to_file(key, "<skipped>")
        self.input_var.set("")
        self.stage_index += 1
        if self.stage_index < len(self.questions):
            if random.random() < 0.3:
                self.reminder_label.config(text=random.choice(["Magnetic thought! Keep going…", "Nice — your answers are shaping a path.", "You're doing great — next question!"]))
                self.after(1200, lambda: self.reminder_label.config(text=""))
            self.show_question()
        else:
            self.finish_funnel()

    def skip_stage(self):
        key = self.questions[self.stage_index]
        self.responses[key] = "<skipped>"
        save_to_file(key, "<skipped>")
        self.input_var.set("")
        self.stage_index += 1
        if self.stage_index < len(self.questions):
            self.show_question()
        else:
            self.finish_funnel()

    def finish_funnel(self):
        thank = random.choice(self.THANK_YOU_MESSAGES)
        self.type_text(thank)
        # remove input and disable buttons
        try:
            self.input_entry.pack_forget()
        except Exception:
            pass
        try:
            self.next_btn.config(state="disabled")
            self.skip_btn.config(state="disabled")
        except Exception:
            pass
        links_frame = tk.Frame(self.container, bg=PRIMARY_BG)
        links_frame.pack(pady=12)
        whatsapp_link = "https://wa.me/2347054015789?text=Hello%20from%20PowerMagnetProgram"
        telegram_link = "https://t.me/PowerMagnetProgram"
        tk.Button(links_frame, text="💬 WhatsApp", bg="#25D366", fg="white", command=lambda: webbrowser.open(whatsapp_link)).pack(side="left", padx=10)
        tk.Button(links_frame, text="📱 Telegram", bg="#0088cc", fg="white", command=lambda: webbrowser.open(telegram_link)).pack(side="left", padx=10)
        tk.Button(self.container, text="🔙 Return to Main Menu", command=self.return_to_menu, bg=CARD_BG, fg=TEXT, padx=12, pady=8).pack(pady=14)

    def show_summary(self):
        if not self.responses:
            messagebox.showinfo("Summary", "No responses yet.")
            return
        parts = []
        for i, q in enumerate(self.questions):
            a = self.responses.get(q, "<no answer>")
            parts.append(f"{i+1}. {q}\n➡ {a}")
        text = "\n\n".join(parts)
        win = tk.Toplevel(self)
        win.title("Your Magnet Funnel Summary")
        win.geometry("720x520")
        txt = scrolledtext.ScrolledText(win, wrap="word")
        txt.pack(fill="both", expand=True, padx=8, pady=8)
        txt.insert("1.0", text)
        txt.config(state="disabled")
        tk.Button(win, text="Close", command=win.destroy).pack(pady=8)
        tk.Button(win, text="Export to file", command=lambda: self.export_summary(text)).pack(pady=6)

    def export_summary(self, text):
        try:
            path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text","*.txt")], initialfile="magnet_summary.txt")
            if path:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
                messagebox.showinfo("Saved", f"Saved to {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def return_to_menu(self):
        try:
            self.destroy()
        except Exception:
            pass

    def invite_reminder_loop(self):
        while True:
            time.sleep(30)
            try:
                msg = random.choice(self.INVITE_MESSAGES)
                self.reminder_label.config(text=msg)
                time.sleep(5)
                self.reminder_label.config(text="")
            except Exception:
                pass

# PowerMagnetFrame that embeds the funnel and other tools
class PowerMagnetFrame(tk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg=PRIMARY_BG, **kwargs)
        header = tk.Frame(self, bg=CARD_BG)
        header.pack(fill="x", pady=(12,8), padx=12)
        tk.Label(header, text="🧲 PowerMagnet — Master Art of Binanme", bg=CARD_BG, fg=ACCENT, font=("Helvetica", 14, "bold")).pack(side="left", padx=8, pady=8)

        self.benefit_idx = 0
        self.benefits = [
            "Boost creative thinking 🤖",
            "Encrypt mindset techniques 🔐",
            "Learn programming & binary 🧠",
            "Train to solve complex puzzles 🚀",
            "Build neural habits & focus ✨"
        ]
        self.benefit_display = tk.Label(header, text=self.benefits[self.benefit_idx], bg=CARD_BG, fg="#9fb6c9", font=("Helvetica", 10))
        self.benefit_display.pack(side="right", padx=6)
        self.after(800, self.rotate_benefit)

        self.content = tk.Frame(self, bg=PRIMARY_BG)
        self.content.pack(fill="both", expand=True, padx=12, pady=6)
        self.show_welcome_splash(duration=3000)
        self.power_level = 0

    def rotate_benefit(self):
        try:
            self.benefit_idx = (self.benefit_idx + 1) % len(self.benefits)
            self.benefit_display.config(text=self.benefits[self.benefit_idx])
        except Exception:
            pass
        self.after(2200, self.rotate_benefit)

    def clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()

    def show_welcome_splash(self, duration=3000):
        self.clear_content()
        splash = tk.Frame(self.content, bg=PRIMARY_BG)
        splash.pack(expand=True, fill="both")
        tk.Label(splash, text="🧲 Welcome to PowerMagnet — Master Art of Binanme", bg=PRIMARY_BG, fg=ACCENT, font=("Helvetica", 16, "bold")).pack(pady=12)
        tk.Label(splash, text="Think in binary. Act in focus.", bg=PRIMARY_BG, fg="#9fb6c9", font=("Helvetica", 12)).pack(pady=6)
        dots = tk.Label(splash, text="", bg=PRIMARY_BG, fg="#9fb6c9", font=("Consolas", 12))
        dots.pack(pady=6)
        start = time.time()
        def animate(i=0):
            dots.config(text="." * (i % 4))
            if time.time() - start < duration/1000.0:
                self.content.after(400, lambda: animate(i+1))
            else:
                self.show_main_menu()
        animate(0)

    def show_main_menu(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=8)
        tk.Label(root, text="PowerMagnet Menu", bg=PRIMARY_BG, fg=ACCENT, font=("Helvetica", 14, "bold")).pack(pady=6)

        grid = tk.Frame(root, bg=PRIMARY_BG)
        grid.pack(expand=True, fill="both")

        menu_items = [
            ("🔢 Encode Thought", self.encode_screen),
            ("🔍 Decode Signal", self.decode_screen),
            ("🎯 Binary Brain Challenge", self.guessing_game_advanced),
            ("💫 Magnet Funnel", self.show_funnel_embedded),
            ("🧠 Neural Binary Training", self.learn_binary_session),
            ("📘 Binary ↔ Alphabet", self.binary_map_session),
            ("💸 Support / Donate", self.donation_page),
            ("👥 Who Should Use This", self.who_should_use),
            ("💼 Hire / Apply", self.hire_apply_page),
        ]

        for idx, (label, cmd) in enumerate(menu_items):
            btn = tk.Button(grid, text=label, command=cmd, bg=CARD_BG, fg=TEXT, bd=0, padx=12, pady=12)
            r = idx // 3
            c = idx % 3
            btn.grid(row=r, column=c, padx=14, pady=12, sticky="nsew")
            grid.grid_columnconfigure(c, weight=1)

    def show_funnel_embedded(self):
        self.clear_content()
        funnel = MagnetFunnelFrame(self.content)
        funnel.pack(fill="both", expand=True)

    def encode_screen(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="Encode Thought ➜ Binary 🤖", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=6)
        entry = tk.Entry(root, font=("Courier New", 12), width=60)
        entry.pack(pady=6)
        output = tk.Text(root, height=6, font=("Courier New", 12))
        output.pack(pady=6, fill="x")
        def do_encode():
            try:
                binary = text_to_binary(entry.get())
                output.delete("1.0", "end")
                output.insert("1.0", binary)
            except Exception as e:
                messagebox.showerror("Encode Error", str(e))
        def copy_output():
            self.clipboard_clear()
            self.clipboard_append(output.get("1.0", "end").strip())
            messagebox.showinfo("Copied", "Binary copied to clipboard.")
        btn_frame = tk.Frame(root, bg=PRIMARY_BG)
        btn_frame.pack(pady=6)
        tk.Button(btn_frame, text="🚀 Transmit", command=do_encode, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btn_frame, text="📋 Copy", command=copy_output, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btn_frame, text="🔙 Back", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)

    def decode_screen(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="Decode Signal ➜ Text 🔎", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=6)
        entry = tk.Entry(root, font=("Courier New", 12), width=60)
        entry.pack(pady=6)
        output = tk.Text(root, height=6, font=("Courier New", 12))
        output.pack(pady=6, fill="x")
        def do_decode():
            try:
                text = binary_to_text(entry.get())
                output.delete("1.0", "end")
                output.insert("1.0", text)
            except Exception as e:
                messagebox.showerror("Decode Error", str(e))
        def copy_output():
            self.clipboard_clear()
            self.clipboard_append(output.get("1.0", "end").strip())
            messagebox.showinfo("Copied", "Text copied to clipboard.")
        btn_frame = tk.Frame(root, bg=PRIMARY_BG)
        btn_frame.pack(pady=6)
        tk.Button(btn_frame, text="🔓 Decode", command=do_decode, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btn_frame, text="📋 Copy", command=copy_output, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btn_frame, text="🔙 Back", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)

    def binary_map_session(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="Binary ↔ Character Map 📘", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=8)
        content = tk.Frame(root, bg=PRIMARY_BG)
        content.pack(fill="both", expand=True)
        left = tk.Frame(content, bg=CARD_BG, padx=8, pady=8)
        left.pack(side="left", fill="both", expand=True, padx=8, pady=8)
        right = tk.Frame(content, bg=CARD_BG, padx=8, pady=8)
        right.pack(side="right", fill="both", expand=True, padx=8, pady=8)
        tk.Label(left, text="Enter text to convert:", bg=CARD_BG, fg="#9fb6c9").pack(anchor="w")
        text_entry = tk.Entry(left, font=("Courier New", 12), width=30)
        text_entry.pack(pady=4)
        tk.Label(left, text="Or paste binary (space separated):", bg=CARD_BG, fg="#9fb6c9").pack(anchor="w")
        bin_entry = tk.Entry(left, font=("Courier New", 12), width=30)
        bin_entry.pack(pady=4)
        res = tk.Text(left, height=10, font=("Courier New", 12))
        res.pack(pady=6, fill="x")
        def map_text():
            t = text_entry.get()
            if not t:
                messagebox.showinfo("Info", "Enter text.")
                return
            output = []
            for ch in t.upper():
                output.append(f"{ch} : {text_to_binary(ch)}")
            res.delete("1.0", "end")
            res.insert("1.0", "\n".join(output))
        def map_binary():
            b = bin_entry.get().strip()
            try:
                txt = binary_to_text(b)
                res.delete("1.0", "end")
                res.insert("1.0", f"Decoded: {txt}")
            except Exception as e:
                messagebox.showerror("Error", str(e))
        tk.Button(left, text="Convert Text → Binary", command=map_text, bg=CARD_BG, fg=TEXT).pack(pady=4)
        tk.Button(left, text="Convert Binary → Text", command=map_binary, bg=CARD_BG, fg=TEXT).pack(pady=4)
        tk.Button(left, text="🔙 Back", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(pady=6)
        tk.Label(right, text="Common ASCII Mappings", bg=CARD_BG, fg=ACCENT).pack()
        table = tk.Text(right, height=20, font=("Courier New", 12))
        table.pack(fill="both", expand=True)
        lines = []
        for i in range(32, 127):
            ch = chr(i)
            lines.append(f"{ch} : {text_to_binary(ch)}")
        table.insert("1.0", "\n".join(lines))
        def copy_table():
            self.clipboard_clear()
            self.clipboard_append(table.get("1.0", "end").strip())
            messagebox.showinfo("Copied", "Mappings copied to clipboard.")
        tk.Button(right, text="📋 Copy Table", command=copy_table, bg=CARD_BG, fg=TEXT).pack(pady=6)

    def learn_binary_session(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="Neural Binary Training 🧠", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=6)
        panel = tk.Frame(root, bg=CARD_BG)
        panel.pack(expand=True, fill="both", padx=8, pady=8)
        current_num = random.randint(1, 255)
        num_label = tk.Label(panel, text=f"Convert to 8-bit binary: {current_num}", font=("Helvetica", 16, "bold"), bg=CARD_BG, fg=ACCENT)
        num_label.pack(pady=10)
        answer_entry = tk.Entry(panel, font=("Courier New", 12), width=20)
        answer_entry.pack()
        feedback = tk.Label(panel, text="", bg=CARD_BG, fg="#9fb6c9")
        feedback.pack(pady=8)
        hint_count = {"left": 3}
        hint_label = tk.Label(panel, text=f"Hints left: {hint_count['left']}", bg=CARD_BG, fg=ACCENT)
        hint_label.pack()
        def give_hint():
            if hint_count["left"] <= 0:
                messagebox.showinfo("No Hints", "No hints left.")
                return
            hint_count["left"] -= 1
            hint_label.config(text=f"Hints left: {hint_count['left']}")
            correct = f"{current_num:08b}"
            variants = [correct]
            for _ in range(2):
                v = list(correct)
                i = random.randint(0, 7)
                v[i] = "1" if v[i] == "0" else "0"
                variants.append("".join(v))
            random.shuffle(variants)
            q = "Which of these is the correct binary?\\n"
            for idx, vv in enumerate(variants, start=1):
                q += f"{idx}. {vv}\\n"
            try:
                choice = simpledialog.askinteger("Hint - Choose", q, minvalue=1, maxvalue=len(variants))
            except Exception:
                choice = None
            if choice is None:
                messagebox.showinfo("Hint", f"Correct binary: {correct}")
            else:
                selected = variants[choice-1]
                if selected == correct:
                    feedback.config(text="✅ Correct choice from hint! Try entering it.")
                else:
                    feedback.config(text=f"❌ That wasn't it. Keep trying.")
        def check_and_next():
            nonlocal current_num
            user = answer_entry.get().strip()
            correct = f"{current_num:08b}"
            if user == correct:
                feedback.config(text="✅ Correct — Neural sync achieved.")
            else:
                feedback.config(text=f"❌ Incorrect. Correct: {correct}")
            current_num = random.randint(1, 255)
            num_label.config(text=f"Convert to 8-bit binary: {current_num}")
            answer_entry.delete(0, "end")
        btns = tk.Frame(panel, bg=CARD_BG)
        btns.pack(pady=6)
        tk.Button(btns, text="Check", command=check_and_next, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btns, text="Hint", command=give_hint, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btns, text="Back", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)

    def guessing_game_advanced(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="🎯 Binary Brain Challenge — Advanced", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=6)
        panel = tk.Frame(root, bg=CARD_BG)
        panel.pack(expand=True, fill="both", padx=8, pady=8)
        challenge_char = random.randint(33, 126)
        challenge_binary = f"{challenge_char:08b}"
        challenge_time_left = {"t": 20}
        challenge_running = {"val": True}
        challenge_score = {"s": 0}
        challenge_hints = {"left": 3}
        bin_label = tk.Label(panel, text=challenge_binary, font=("Courier New", 28), bg=CARD_BG, fg=ACCENT)
        bin_label.pack(pady=8)
        entry = tk.Entry(panel, font=("Courier New", 12), width=12)
        entry.pack()
        hint_label = tk.Label(panel, text=f"Hints left: {challenge_hints['left']}", bg=CARD_BG, fg="#9fb6c9")
        hint_label.pack(pady=6)
        bin_timer_label = tk.Label(panel, text=f"{challenge_time_left['t']:08b} (binary seconds left)", font=("Helvetica", 12), bg=CARD_BG, fg=ACCENT)
        bin_timer_label.pack()
        result_label = tk.Label(panel, text="", bg=CARD_BG, fg="#9fb6c9")
        result_label.pack(pady=8)
        def provide_hint():
            if challenge_hints["left"] <= 0:
                messagebox.showinfo("No Hints", "No hints left for this round.")
                return
            challenge_hints["left"] -= 1
            hint_label.config(text=f"Hints left: {challenge_hints['left']}")
            ch = chr(challenge_char)
            first4 = challenge_binary[:4]
            options = [challenge_binary]
            for _ in range(2):
                v = list(challenge_binary)
                i = random.randint(0,7)
                v[i] = "1" if v[i] == "0" else "0"
                options.append("".join(v))
            random.shuffle(options)
            q = "Which binary matches the above character?\\n"
            for idx, vv in enumerate(options, start=1):
                q += f"{idx}. {vv}\\n"
            try:
                choice = simpledialog.askinteger("Hint Choice", q, minvalue=1, maxvalue=len(options))
            except Exception:
                choice = None
            if choice is None:
                messagebox.showinfo("Hint", f"First 4 bits: {first4}")
            else:
                if options[choice-1] == challenge_binary:
                    result_label.config(text="✅ Hint choice correct — use it to answer.")
                else:
                    result_label.config(text=f"❌ Not correct. Keep trying.")
        def submit_guess():
            guess = entry.get()
            if not guess:
                return
            if len(guess) != 1:
                messagebox.showwarning("Input", "Enter exactly one character.")
                return
            if guess == chr(challenge_char):
                result_label.config(text="✅ Correct!")
                challenge_score["s"] += 1
            else:
                result_label.config(text=f"❌ Wrong. It was '{chr(challenge_char)}'.")
            next_round()
        def next_round():
            nonlocal challenge_char, challenge_binary, challenge_time_left, challenge_hints
            challenge_char = random.randint(33, 126)
            challenge_binary = f"{challenge_char:08b}"
            challenge_time_left = {"t": 20}
            challenge_hints = {"left": 3}
            bin_label.config(text=challenge_binary)
            entry.delete(0, "end")
            bin_timer_label.config(text=f"{challenge_time_left['t']:08b} (binary seconds left)")
            hint_label.config(text=f"Hints left: {challenge_hints['left']}")
            result_label.config(text="")
        def tick():
            if not challenge_running["val"]:
                return
            if challenge_time_left["t"] <= 0:
                result_label.config(text=f"⏱ Time! It was '{chr(challenge_char)}'")
                next_round()
                return
            challenge_time_left["t"] -= 1
            bin_timer_label.config(text=f"{challenge_time_left['t']:08b} (binary seconds left)")
            panel.after(1000, tick)
        entry.bind("<Return>", lambda e: submit_guess())
        btns = tk.Frame(panel, bg=CARD_BG)
        btns.pack(pady=8)
        tk.Button(btns, text="Submit", command=submit_guess, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btns, text="Hint", command=provide_hint, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tk.Button(btns, text="Quit", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(side="left", padx=6)
        tick()

    def donation_page(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="Support PowerMagnetProgram 💸", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=8)
        panel = tk.Frame(root, bg=CARD_BG)
        panel.pack(padx=8, pady=8, fill="both", expand=True)
        tk.Label(panel, text="Donate via Moniepoint (Nigeria)", bg=CARD_BG, fg="#9fb6c9").pack(anchor="w", padx=8, pady=4)
        tk.Label(panel, text="Account: 7054015789 — Payee: PowerMagnetProgram", bg=CARD_BG, fg=ACCENT).pack(anchor="w", padx=8)
        tk.Label(panel, text="Crypto Donation (optional):", bg=CARD_BG, fg="#9fb6c9").pack(anchor="w", padx=8, pady=(12,4))
        crypto_entry = tk.Entry(panel, width=50)
        crypto_entry.insert(0, "Paste wallet address (BTC/ETH/USDT...)")
        crypto_entry.pack(padx=8, pady=4)
        tk.Button(panel, text="Donate / Support", command=lambda: messagebox.showinfo("Thanks", f"Thanks for considering support!\\nMoniepoint: 7054015789\\nCrypto: {crypto_entry.get()}"), bg=CARD_BG, fg=TEXT).pack(pady=10)
        tk.Button(panel, text="🔙 Back", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(pady=6)

    def who_should_use(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="Who Should Use PowerMagnet Binanme? 👥", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=8)
        panel = tk.Frame(root, bg=CARD_BG)
        panel.pack(fill="both", expand=True, padx=8, pady=8)
        ARTICLES = {
            "students": {
                "title": "Students: Why Master Art of Binanme helps you learn faster",
                "body": "Students benefit from binary thinking because it trains decision-making and logic. Master Art of Binanme breaks down binary into playful exercises and real-life analogies."
            },
            "programmers": {
                "title": "Programmers & Hackers: Improve your low-level intuition",
                "body": "Programmers strengthen their low-level intuition by practicing binary transformations and pattern recognition."
            },
            "entrepreneurs": {
                "title": "Entrepreneurs: Binary clarity for better decisions",
                "body": "Entrepreneurs gain clarity by reducing complex decisions to binary choices."
            }
        }
        for k in ARTICLES:
            a = ARTICLES[k]
            frame = tk.Frame(panel, bg=CARD_BG)
            frame.pack(fill="x", padx=12, pady=6)
            tk.Label(frame, text=a["title"], bg=CARD_BG, fg="#9fb6c9", font=("Helvetica", 10)).pack(side="left")
            tk.Button(frame, text="Read", command=lambda a=a: self.show_article_window(a), bg=CARD_BG, fg=TEXT).pack(side="right")
        tk.Button(panel, text="🔙 Back", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(pady=10)

    def show_article_window(self, a):
        win = tk.Toplevel(self)
        win.title(a.get("title", "Article"))
        win.geometry("560x360")
        win.configure(bg=CARD_BG)
        tk.Label(win, text=a["title"], font=("Helvetica", 12, "bold"), bg=CARD_BG, fg=ACCENT).pack(pady=8)
        txt = tk.Text(win, wrap="word", bg=CARD_BG, fg="#9fb6c9")
        txt.pack(expand=True, fill="both", padx=12, pady=8)
        txt.insert("1.0", a["body"])
        txt.config(state="disabled")
        tk.Button(win, text="Close", command=win.destroy, bg=CARD_BG, fg=TEXT).pack(pady=6)

    def hire_apply_page(self):
        self.clear_content()
        root = tk.Frame(self.content, bg=PRIMARY_BG)
        root.pack(expand=True, fill="both", padx=12, pady=12)
        tk.Label(root, text="Work with PowerMagnetProgram", font=("Helvetica", 12, "bold"), fg=ACCENT, bg=PRIMARY_BG).pack(pady=8)
        panel = tk.Frame(root, bg=CARD_BG)
        panel.pack(fill="both", expand=True, padx=8, pady=8)
        tk.Label(panel, text="Hire a Powerful Magnetic Programmer 💼", bg=CARD_BG, fg="#9fb6c9").pack(anchor="w", padx=8, pady=6)
        tk.Button(panel, text="Contact Us", command=lambda: messagebox.showinfo("Contact", "Email admin@powermagnet (demo)"), bg=CARD_BG, fg=TEXT).pack(pady=6)
        tk.Button(panel, text="🔙 Back", command=self.show_main_menu, bg=CARD_BG, fg=TEXT).pack(pady=10)

    def inc_power(self, amount=1):
        self.power_level += amount

# Visualizer frame (simple)
class BinaryVisualizerFrame(tk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg="#040c16", **kwargs)
        self.canvas = tk.Canvas(self, bg="#040c16", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=8, pady=8)
        ctrl = tk.Frame(self, bg="#061021")
        ctrl.pack(fill="x", side="bottom", padx=8, pady=8)
        self.var = tk.StringVar()
        tk.Entry(ctrl, textvariable=self.var, width=30, bg="#073246", fg="#cfeef0").grid(row=0, column=0, padx=6)
        tk.Button(ctrl, text="Encode Text", bg="#0b7b7b", fg="white", command=self.encode_text).grid(row=0, column=1, padx=4)
        tk.Button(ctrl, text="Clear", bg="#aa5f2e", fg="white", command=self.clear).grid(row=0, column=4, padx=4)
        self.binary = ""
    def encode_text(self):
        t = self.var.get()
        if not t: return
        self.binary = text_to_binary(t)
        self.canvas.delete("all")
        self.canvas.create_text(200,100,text=self.binary[:200]+"...", fill="#15f4ee", font=("Consolas",14,"bold"))
    def clear(self):
        self.canvas.delete("all")

class ChatFrame(tk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, bg=PRIMARY_BG, **kwargs)
        tk.Label(self, text="💬 Offline Chat", fg=ACCENT, bg=PRIMARY_BG, font=("Helvetica", 14, "bold")).pack(pady=10)
        self.entry = tk.Entry(self, width=80)
        self.entry.pack(pady=6)
        tk.Button(self, text="Ask", bg=CARD_BG, fg=TEXT, command=self.ask).pack(pady=4)
        self.output = scrolledtext.ScrolledText(self, wrap="word", bg="#0b1214", fg="#dfffe6")
        self.output.pack(fill="both", expand=True, padx=10, pady=10)
    def ask(self):
        q = self.entry.get().strip()
        if not q: return
        a = local_brain(q)
        self.output.delete("1.0", "end")
        self.output.insert("1.0", f"Q: {q}\n\nA: {a}")

# Main application window
class MasterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🌌 PowerMagnetProgram — Master Art of Binanme")
        self.geometry("1100x720")
        self.configure(bg=PRIMARY_BG)
        header = tk.Label(self, text="🧲 PowerMagnetProgram", font=("Helvetica", 18, "bold"), fg=ACCENT, bg=PRIMARY_BG)
        header.pack(pady=10)
        main = tk.Frame(self, bg=PRIMARY_BG)
        main.pack(fill="both", expand=True, padx=12, pady=8)
        menu = tk.Frame(main, width=240, bg=CARD_BG)
        menu.pack(side="left", fill="y", padx=(0,12), pady=6)
        self.content = tk.Frame(main, bg=PRIMARY_BG)
        self.content.pack(side="right", fill="both", expand=True)
        self.pages = {
            "Dashboard": DashboardFrame,
            "💫 Magnet Funnel": MagnetFunnelFrame,
            "PowerMagnet": PowerMagnetFrame,
            "Binary Visualizer": BinaryVisualizerFrame,
            "Chat (Offline)": ChatFrame
        }
        for name in self.pages:
            btn = tk.Button(menu, text=name, bg=ACCENT, fg="black", command=lambda n=name: self.show_page(n))
            btn.pack(fill="x", padx=16, pady=8)
        tk.Button(menu, text="Toggle Theme", bg="#2f9e44", fg="white", command=self.toggle_theme).pack(fill="x", padx=16, pady=(10,12))
        self.current = None
        self.show_page("Dashboard")
    def show_page(self, name):
        if self.current:
            try:
                self.current.destroy()
            except Exception:
                pass
        FrameClass = self.pages.get(name)
        if FrameClass:
            frame = FrameClass(self.content)
            frame.pack(fill="both", expand=True)
            self.current = frame
    def toggle_theme(self):
        # simple placeholder: does nothing in tkinter mode
        pass

if __name__ == "__main__":
    init_response_files()
    app = MasterApp()
    app.mainloop()
