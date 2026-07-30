import customtkinter as ctk
from calculator_engine import CalculatorEngine

# Tema Ayarları (Dark Mod ve Mavi/Turuncu Aksan)
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class AdvancedCalculatorUI:

    def __init__(self, root):
        self.root = root
        self.engine = CalculatorEngine()

        self.root.title("Gelişmiş Modern Hesap Makinesi")
        self.root.geometry("620x580")
        self.root.minsize(580, 520)

        self.input_text = ""

        self._build_layout()
        self._bind_keyboard()

    def _build_layout(self):
        # Ana Çerçeve
        main_frame = ctk.CTkFrame(self.root, corner_radius=15)
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)

        # --- SOL TARAF: Hesap Makinesi Gövdesi ---
        calc_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        calc_frame.pack(side="left", fill="both", expand=True, padx=(10, 5))

        # Ekran
        self.display = ctk.CTkEntry(
            calc_frame,
            font=("Consolas", 28, "bold"),
            height=65,
            justify="right",
            corner_radius=10,
            border_width=2,
            border_color="#3A3A3C",
            fg_color="#1C1C1E",
            text_color="#FFFFFF",
        )
        self.display.pack(fill="x", pady=(10, 15))

        # Tuş Izgarası (Grid)
        buttons_frame = ctk.CTkFrame(calc_frame, fg_color="transparent")
        buttons_frame.pack(fill="both", expand=True)

        buttons = [
            ("C", 0, 0, "danger"),
            ("(", 0, 1, "func"),
            (")", 0, 2, "func"),
            ("÷", 0, 3, "action"),
            ("sin", 1, 0, "func"),
            ("cos", 1, 1, "func"),
            ("tan", 1, 2, "func"),
            ("×", 1, 3, "action"),
            ("7", 2, 0, "num"),
            ("8", 2, 1, "num"),
            ("9", 2, 2, "num"),
            ("-", 2, 3, "action"),
            ("4", 3, 0, "num"),
            ("5", 3, 1, "num"),
            ("6", 3, 2, "num"),
            ("+", 3, 3, "action"),
            ("1", 4, 0, "num"),
            ("2", 4, 1, "num"),
            ("3", 4, 2, "num"),
            ("^", 4, 3, "action"),
            ("0", 5, 0, "num"),
            (".", 5, 1, "num"),
            ("√", 5, 2, "func"),
            ("=", 5, 3, "equal"),
        ]

        colors = {
            "num": ("#2C2C2E", "#3A3A3C"),
            "func": ("#3A3A3C", "#48484A"),
            "action": ("#FF9F0A", "#FFB340"),
            "danger": ("#FF453A", "#FF6961"),
            "equal": ("#30D158", "#34C759"),
        }

        for i in range(6):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            buttons_frame.grid_columnconfigure(j, weight=1)

        for text, row, col, style in buttons:
            bg_color, hover_color = colors[style]
            btn = ctk.CTkButton(
                buttons_frame,
                text=text,
                font=("Segoe UI", 16, "bold"),
                fg_color=bg_color,
                hover_color=hover_color,
                corner_radius=10,
                command=lambda t=text: self._on_button_click(t),
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)

        # --- SAĞ TARAF: Geçmiş Paneli ---
        history_frame = ctk.CTkFrame(
            main_frame, width=190, fg_color="#1C1C1E", corner_radius=12
        )
        history_frame.pack(side="right", fill="both", padx=(5, 10), pady=10)

        lbl_history = ctk.CTkLabel(
            history_frame,
            text="İşlem Geçmişi",
            font=("Segoe UI", 13, "bold"),
            text_color="#8E8E93",
        )
        lbl_history.pack(pady=(10, 5))

        self.history_textbox = ctk.CTkTextbox(
            history_frame,
            font=("Consolas", 11),
            fg_color="transparent",
            text_color="#30D158",
            activate_scrollbars=True,
        )
        self.history_textbox.pack(fill="both", expand=True, padx=5, pady=5)

        btn_clear_hist = ctk.CTkButton(
            history_frame,
            text="Temizle",
            font=("Segoe UI", 11),
            fg_color="#2C2C2E",
            hover_color="#3A3A3C",
            height=28,
            command=self._clear_history,
        )
        btn_clear_hist.pack(fill="x", padx=10, pady=(5, 10))

    def _on_button_click(self, char):
        if char == "C":
            self.input_text = ""
            self._update_display()
        elif char == "=":
            self._calculate()
        elif char == "√":
            self.input_text += "sqrt("
            self._update_display()
        elif char in ("sin", "cos", "tan"):
            self.input_text += f"{char}("
            self._update_display()
        else:
            self.input_text += str(char)
            self._update_display()

    def _update_display(self):
        self.display.delete(0, "end")
        self.display.insert(0, self.input_text)

    def _calculate(self):
        try:
            result = self.engine.evaluate(self.input_text)
            self.input_text = result
            self._update_display()
            self._refresh_history_ui()
        except ValueError as err:
            self.display.delete(0, "end")
            self.display.insert(0, f"Hata: {err}")

    def _refresh_history_ui(self):
        self.history_textbox.configure(state="normal")
        self.history_textbox.delete("1.0", "end")
        for item in reversed(self.engine.get_history()):
            self.history_textbox.insert("end", f"{item}\n")
        self.history_textbox.configure(state="disabled")

    def _clear_history(self):
        self.engine.clear_history()
        self._refresh_history_ui()

    def _bind_keyboard(self):
        self.root.bind("<Key>", self._on_key_press)

    def _on_key_press(self, event):
        if event.char in "0123456789.+-*/()":
            char_map = {"*": "×", "/": "÷"}
            char = char_map.get(event.char, event.char)
            self.input_text += char
            self._update_display()
        elif event.keysym == "Return":
            self._calculate()
        elif event.keysym == "BackSpace":
            self.input_text = self.input_text[:-1]
            self._update_display()
        elif event.keysym == "Escape":
            self.input_text = ""
            self._update_display()