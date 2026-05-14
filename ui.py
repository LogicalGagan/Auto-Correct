import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from app_info import (
    APP_AUTHOR,
    APP_DESCRIPTION,
    APP_NAME,
    APP_REPOSITORY,
    APP_VERSION,
)
from settings import AppSettings, get_app_dir, get_settings_path

SKY_BLUE = "#4DB8FF"
SKY_BLUE_DARK = "#1C7ED6"
SKY_BLUE_SOFT = "#EAF6FF"
INK = "#12324A"
MUTED = "#4E6A80"


class SettingsWindowManager:
    def __init__(
        self,
        load_settings,
        save_settings,
        open_folder,
        preview_text,
        export_settings,
        import_settings,
    ) -> None:
        self._load_settings = load_settings
        self._save_settings = save_settings
        self._open_folder = open_folder
        self._preview_text = preview_text
        self._export_settings = export_settings
        self._import_settings = import_settings
        self._lock = threading.Lock()
        self._thread = None
        self._root = None

    def show(self) -> None:
        with self._lock:
            if self._root is not None:
                self._root.after(0, self._focus_existing_window)
                return

            self._thread = threading.Thread(target=self._run_window, daemon=True)
            self._thread.start()

    def _focus_existing_window(self) -> None:
        if self._root is None:
            return
        self._root.deiconify()
        self._root.lift()
        self._root.focus_force()

    def _run_window(self) -> None:
        settings = self._load_settings()
        root = tk.Tk()
        root.title(f"{APP_NAME} Settings")
        root.geometry("860x720")
        root.minsize(780, 660)
        root.configure(bg=SKY_BLUE_SOFT)

        style = ttk.Style(root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("App.TFrame", background=SKY_BLUE_SOFT)
        style.configure("Card.TFrame", background="white")
        style.configure("Muted.TLabel", background="white", foreground=MUTED)
        style.configure("Body.TLabel", background="white", foreground=INK)
        style.configure("Section.TLabelframe", background="white", foreground=INK)
        style.configure("Section.TLabelframe.Label", background="white", foreground=INK)
        style.configure("App.TCheckbutton", background="white", foreground=INK)
        style.configure("App.TButton", padding=(12, 8))
        style.configure(
            "Accent.TButton",
            padding=(14, 9),
            background=SKY_BLUE_DARK,
            foreground="white",
        )
        style.map(
            "Accent.TButton",
            background=[("active", "#1769B2")],
            foreground=[("active", "white")],
        )
        style.configure("TNotebook", background=SKY_BLUE_SOFT, borderwidth=0)
        style.configure("TNotebook.Tab", padding=(14, 8))

        with self._lock:
            self._root = root

        enabled_var = tk.BooleanVar(value=settings.enabled)
        startup_var = tk.BooleanVar(value=settings.launch_at_startup)
        status_var = tk.StringVar(
            value="Save changes to apply them instantly across the app."
        )

        shell = ttk.Frame(root, style="App.TFrame", padding=18)
        shell.pack(fill="both", expand=True)
        shell.columnconfigure(0, weight=1)
        shell.rowconfigure(1, weight=1)

        header = tk.Frame(shell, bg=SKY_BLUE, bd=0, highlightthickness=0)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        header.columnconfigure(1, weight=1)

        logo = tk.Canvas(
            header,
            width=76,
            height=76,
            bg=SKY_BLUE,
            highlightthickness=0,
            bd=0,
        )
        logo.grid(row=0, column=0, rowspan=2, padx=(18, 14), pady=18)
        self._draw_logo(logo)

        tk.Label(
            header,
            text=APP_NAME,
            bg=SKY_BLUE,
            fg="white",
            font=("Segoe UI Semibold", 20),
        ).grid(row=0, column=1, sticky="sw", pady=(18, 2))
        tk.Label(
            header,
            text="Sky-blue typing assistant for fast, offline system-wide correction.",
            bg=SKY_BLUE,
            fg="white",
            font=("Segoe UI", 10),
        ).grid(row=1, column=1, sticky="nw", pady=(0, 18))

        body_card = ttk.Frame(shell, style="Card.TFrame", padding=18)
        body_card.grid(row=1, column=0, sticky="nsew")
        body_card.columnconfigure(0, weight=1)
        body_card.rowconfigure(1, weight=1)

        top_bar = ttk.Frame(body_card, style="Card.TFrame")
        top_bar.grid(row=0, column=0, sticky="ew", pady=(0, 14))
        top_bar.columnconfigure(0, weight=1)
        top_bar.columnconfigure(1, weight=1)

        status_card = tk.Frame(top_bar, bg="#F2FAFF", bd=0, highlightthickness=1)
        status_card.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        tk.Label(
            status_card,
            text="Autocorrect",
            bg="#F2FAFF",
            fg=MUTED,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", padx=12, pady=(10, 0))
        self._status_value = tk.Label(
            status_card,
            text="On" if settings.enabled else "Off",
            bg="#F2FAFF",
            fg=SKY_BLUE_DARK,
            font=("Segoe UI Semibold", 16),
        )
        self._status_value.pack(anchor="w", padx=12, pady=(2, 10))

        startup_card = tk.Frame(top_bar, bg="#F2FAFF", bd=0, highlightthickness=1)
        startup_card.grid(row=0, column=1, sticky="ew", padx=(8, 0))
        tk.Label(
            startup_card,
            text="Launch at startup",
            bg="#F2FAFF",
            fg=MUTED,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", padx=12, pady=(10, 0))
        self._startup_value = tk.Label(
            startup_card,
            text="Enabled" if settings.launch_at_startup else "Disabled",
            bg="#F2FAFF",
            fg=SKY_BLUE_DARK,
            font=("Segoe UI Semibold", 16),
        )
        self._startup_value.pack(anchor="w", padx=12, pady=(2, 10))

        notebook = ttk.Notebook(body_card)
        notebook.grid(row=1, column=0, sticky="nsew")

        general_tab = ttk.Frame(notebook, style="Card.TFrame", padding=18)
        words_tab = ttk.Frame(notebook, style="Card.TFrame", padding=18)
        preview_tab = ttk.Frame(notebook, style="Card.TFrame", padding=18)
        about_tab = ttk.Frame(notebook, style="Card.TFrame", padding=18)
        notebook.add(general_tab, text="General")
        notebook.add(words_tab, text="Words")
        notebook.add(preview_tab, text="Try It")
        notebook.add(about_tab, text="About")

        general_tab.columnconfigure(0, weight=1)
        words_tab.columnconfigure(0, weight=1)
        words_tab.rowconfigure(1, weight=1)
        preview_tab.columnconfigure(0, weight=1)
        preview_tab.rowconfigure(4, weight=1)
        about_tab.columnconfigure(0, weight=1)

        ttk.Label(
            general_tab,
            text="Core Controls",
            style="Body.TLabel",
            font=("Segoe UI Semibold", 12),
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            general_tab,
            text="These settings affect how AutoCorrect behaves across Windows.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 14))

        options = ttk.LabelFrame(general_tab, text="Behavior", style="Section.TLabelframe")
        options.grid(row=2, column=0, sticky="ew")
        options.columnconfigure(0, weight=1)

        ttk.Checkbutton(
            options,
            text="Enable real-time autocorrect",
            variable=enabled_var,
            style="App.TCheckbutton",
            command=lambda: self._update_cards(enabled_var, startup_var),
        ).grid(row=0, column=0, sticky="w", padx=12, pady=(12, 6))
        ttk.Label(
            options,
            text="Corrects the last word when you press Space or Enter.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", padx=34, pady=(0, 10))
        ttk.Checkbutton(
            options,
            text="Launch AutoCorrect when Windows starts",
            variable=startup_var,
            style="App.TCheckbutton",
            command=lambda: self._update_cards(enabled_var, startup_var),
        ).grid(row=2, column=0, sticky="w", padx=12, pady=(6, 6))
        ttk.Label(
            options,
            text="Keeps the assistant ready without opening it manually each time.",
            style="Muted.TLabel",
        ).grid(row=3, column=0, sticky="w", padx=34, pady=(0, 12))

        tools = ttk.LabelFrame(general_tab, text="Maintenance", style="Section.TLabelframe")
        tools.grid(row=3, column=0, sticky="ew", pady=(14, 0))
        tools.columnconfigure(0, weight=1)

        ttk.Label(
            tools,
            text="Import or export settings files so users can back up and move their setup.",
            style="Muted.TLabel",
        ).grid(row=0, column=0, sticky="w", padx=12, pady=(12, 12))

        tools_buttons = ttk.Frame(tools, style="Card.TFrame")
        tools_buttons.grid(row=1, column=0, sticky="w", padx=12, pady=(0, 12))

        ttk.Label(
            words_tab,
            text="Word Rules",
            style="Body.TLabel",
            font=("Segoe UI Semibold", 12),
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            words_tab,
            text="Teach the app which words to leave alone and which typos to fix your way.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 14))

        words_split = tk.PanedWindow(
            words_tab,
            orient="horizontal",
            sashwidth=6,
            bg="white",
            bd=0,
            relief="flat",
        )
        words_split.grid(row=2, column=0, sticky="nsew")

        ignored_wrap = ttk.LabelFrame(words_split, text="Ignored Words", style="Section.TLabelframe")
        ignored_wrap.columnconfigure(0, weight=1)
        ignored_wrap.rowconfigure(1, weight=1)
        ttk.Label(
            ignored_wrap,
            text="One word per line. Good for names, brands, and special terms.",
            style="Muted.TLabel",
        ).grid(row=0, column=0, sticky="w", padx=12, pady=(10, 8))
        ignored_text = tk.Text(
            ignored_wrap,
            height=16,
            wrap="word",
            relief="flat",
            bg="#F9FCFF",
            fg=INK,
            insertbackground=INK,
            font=("Consolas", 10),
        )
        ignored_scroll = ttk.Scrollbar(ignored_wrap, orient="vertical", command=ignored_text.yview)
        ignored_text.configure(yscrollcommand=ignored_scroll.set)
        ignored_text.grid(row=1, column=0, sticky="nsew", padx=(12, 0), pady=(0, 12))
        ignored_scroll.grid(row=1, column=1, sticky="ns", padx=(0, 12), pady=(0, 12))
        ignored_text.insert("1.0", "\n".join(settings.ignored_words))

        replacements_wrap = ttk.LabelFrame(
            words_split,
            text="Custom Replacements",
            style="Section.TLabelframe",
        )
        replacements_wrap.columnconfigure(0, weight=1)
        replacements_wrap.rowconfigure(1, weight=1)
        ttk.Label(
            replacements_wrap,
            text="One rule per line using typo=correction. Example: wnat=want",
            style="Muted.TLabel",
        ).grid(row=0, column=0, sticky="w", padx=12, pady=(10, 8))
        replacements_text = tk.Text(
            replacements_wrap,
            height=16,
            wrap="word",
            relief="flat",
            bg="#F9FCFF",
            fg=INK,
            insertbackground=INK,
            font=("Consolas", 10),
        )
        replacements_scroll = ttk.Scrollbar(
            replacements_wrap, orient="vertical", command=replacements_text.yview
        )
        replacements_text.configure(yscrollcommand=replacements_scroll.set)
        replacements_text.grid(row=1, column=0, sticky="nsew", padx=(12, 0), pady=(0, 12))
        replacements_scroll.grid(row=1, column=1, sticky="ns", padx=(0, 12), pady=(0, 12))
        replacements_text.insert(
            "1.0",
            "\n".join(
                f"{wrong}={corrected}"
                for wrong, corrected in settings.custom_replacements.items()
            ),
        )

        words_split.add(ignored_wrap, minsize=280)
        words_split.add(replacements_wrap, minsize=320)

        ttk.Label(
            preview_tab,
            text="Preview Corrections",
            style="Body.TLabel",
            font=("Segoe UI Semibold", 12),
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            preview_tab,
            text="Try text here to see how the current live autocorrect engine responds.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 12))

        preview_input = tk.Text(
            preview_tab,
            height=8,
            wrap="word",
            relief="flat",
            bg="#F9FCFF",
            fg=INK,
            insertbackground=INK,
            font=("Segoe UI", 10),
        )
        preview_input.grid(row=2, column=0, sticky="nsew")

        preview_actions = ttk.Frame(preview_tab, style="Card.TFrame")
        preview_actions.grid(row=3, column=0, sticky="ew", pady=(12, 12))

        preview_output = tk.Text(
            preview_tab,
            height=10,
            wrap="word",
            relief="flat",
            bg="#F2FAFF",
            fg=INK,
            state="disabled",
            font=("Segoe UI", 10),
        )
        preview_output.grid(row=4, column=0, sticky="nsew")

        ttk.Label(
            about_tab,
            text="About This Build",
            style="Body.TLabel",
            font=("Segoe UI Semibold", 12),
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            about_tab,
            text="Helpful release information for users, testers, and contributors.",
            style="Muted.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 14))

        about_box = tk.Text(
            about_tab,
            height=16,
            wrap="word",
            relief="flat",
            bg="#F9FCFF",
            fg=INK,
            font=("Segoe UI", 10),
        )
        about_box.grid(row=2, column=0, sticky="nsew")
        about_box.insert(
            "1.0",
            "\n".join(
                [
                    f"App: {APP_NAME}",
                    f"Version: {APP_VERSION}",
                    f"Author: {APP_AUTHOR}",
                    f"Description: {APP_DESCRIPTION}",
                    f"Repository: {APP_REPOSITORY}",
                    f"Settings file: {get_settings_path()}",
                    f"Settings folder: {get_app_dir()}",
                    "",
                    "Known limitations:",
                    "- Uses typo correction, not full language understanding.",
                    "- Protected or elevated apps may block simulated typing.",
                    "- Very short words are intentionally corrected less aggressively.",
                ]
            ),
        )
        about_box.configure(state="disabled")

        def set_preview_output(text: str) -> None:
            preview_output.configure(state="normal")
            preview_output.delete("1.0", "end")
            preview_output.insert("1.0", text)
            preview_output.configure(state="disabled")

        def collect_settings() -> AppSettings:
            return AppSettings(
                enabled=enabled_var.get(),
                launch_at_startup=startup_var.get(),
                ignored_words=self._parse_words(ignored_text.get("1.0", "end")),
                custom_replacements=self._parse_replacements(
                    replacements_text.get("1.0", "end")
                ),
            )

        def load_into_form(updated: AppSettings) -> None:
            enabled_var.set(updated.enabled)
            startup_var.set(updated.launch_at_startup)
            ignored_text.delete("1.0", "end")
            ignored_text.insert("1.0", "\n".join(updated.ignored_words))
            replacements_text.delete("1.0", "end")
            replacements_text.insert(
                "1.0",
                "\n".join(
                    f"{wrong}={corrected}"
                    for wrong, corrected in updated.custom_replacements.items()
                ),
            )
            self._update_cards(enabled_var, startup_var)

        def handle_preview() -> None:
            sample = preview_input.get("1.0", "end").strip()
            if not sample:
                set_preview_output("Type a sample above, then click Preview.")
                return
            corrected = self._preview_text(sample)
            set_preview_output(corrected)

        def handle_open_folder() -> None:
            self._open_folder()

        def handle_save() -> None:
            try:
                updated = collect_settings()
            except ValueError as exc:
                messagebox.showerror("Invalid Settings", str(exc), parent=root)
                return

            self._save_settings(updated)
            self._update_cards(enabled_var, startup_var)
            status_var.set("Saved. Changes are live immediately across the app.")

        def handle_reload() -> None:
            latest = self._load_settings()
            load_into_form(latest)
            status_var.set("Reloaded the latest saved settings.")

        def handle_reset_defaults() -> None:
            if not messagebox.askyesno(
                "Reset Settings",
                "Reset the form to default settings? Unsaved edits will be lost.",
                parent=root,
            ):
                return
            load_into_form(AppSettings())
            status_var.set("Reset the form to the built-in defaults.")

        def handle_export() -> None:
            try:
                current = collect_settings()
            except ValueError as exc:
                messagebox.showerror("Invalid Settings", str(exc), parent=root)
                return

            target = filedialog.asksaveasfilename(
                parent=root,
                title="Export Settings",
                defaultextension=".json",
                initialfile="autocorrect-settings.json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            )
            if not target:
                return
            export_path = self._export_settings(target, current)
            status_var.set(f"Exported settings to {export_path}.")

        def handle_import() -> None:
            source = filedialog.askopenfilename(
                parent=root,
                title="Import Settings",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            )
            if not source:
                return
            try:
                imported = self._import_settings(source)
            except Exception as exc:
                messagebox.showerror("Import Failed", str(exc), parent=root)
                return
            load_into_form(imported)
            self._save_settings(imported)
            status_var.set(f"Imported settings from {source}.")

        ttk.Button(
            tools_buttons,
            text="Import Settings",
            style="App.TButton",
            command=handle_import,
        ).pack(side="left")
        ttk.Button(
            tools_buttons,
            text="Export Settings",
            style="App.TButton",
            command=handle_export,
        ).pack(side="left", padx=(10, 0))
        ttk.Button(
            tools_buttons,
            text="Reset Form to Defaults",
            style="App.TButton",
            command=handle_reset_defaults,
        ).pack(side="left", padx=(10, 0))

        ttk.Button(
            preview_actions,
            text="Preview Correction",
            style="Accent.TButton",
            command=handle_preview,
        ).pack(side="left")
        ttk.Button(
            preview_actions,
            text="Clear",
            style="App.TButton",
            command=lambda: (
                preview_input.delete("1.0", "end"),
                set_preview_output(""),
            ),
        ).pack(side="left", padx=(10, 0))

        footer = ttk.Frame(body_card, style="Card.TFrame")
        footer.grid(row=2, column=0, sticky="ew", pady=(16, 0))
        footer.columnconfigure(0, weight=1)

        ttk.Label(
            footer,
            textvariable=status_var,
            style="Muted.TLabel",
        ).grid(row=0, column=0, sticky="w")

        buttons = ttk.Frame(footer, style="Card.TFrame")
        buttons.grid(row=0, column=1, sticky="e")

        ttk.Button(
            buttons,
            text="Open Settings Folder",
            style="App.TButton",
            command=handle_open_folder,
        ).pack(side="left")
        ttk.Button(
            buttons,
            text="Reload Saved",
            style="App.TButton",
            command=handle_reload,
        ).pack(side="left", padx=(10, 0))
        ttk.Button(
            buttons,
            text="Close",
            style="App.TButton",
            command=lambda: on_close(),
        ).pack(side="left", padx=(10, 0))
        ttk.Button(
            buttons,
            text="Save Changes",
            style="Accent.TButton",
            command=handle_save,
        ).pack(side="left", padx=(10, 0))

        self._update_cards(enabled_var, startup_var)
        set_preview_output("Preview results will appear here.")

        def on_close() -> None:
            with self._lock:
                self._root = None
            root.destroy()

        root.protocol("WM_DELETE_WINDOW", on_close)
        root.mainloop()

    def _update_cards(self, enabled_var, startup_var) -> None:
        self._status_value.config(text="On" if enabled_var.get() else "Off")
        self._startup_value.config(
            text="Enabled" if startup_var.get() else "Disabled"
        )

    @staticmethod
    def _draw_logo(canvas: tk.Canvas) -> None:
        canvas.create_oval(6, 6, 70, 70, fill="white", outline="")
        canvas.create_oval(12, 12, 64, 64, fill="#D7F0FF", outline="")
        canvas.create_text(
            38,
            32,
            text="A",
            fill=SKY_BLUE_DARK,
            font=("Segoe UI Black", 28),
        )
        canvas.create_line(
            24,
            50,
            33,
            58,
            53,
            36,
            fill=SKY_BLUE_DARK,
            width=4,
            smooth=True,
        )

    @staticmethod
    def _parse_words(raw_text: str) -> list[str]:
        words = []
        for line in raw_text.splitlines():
            stripped = line.strip().lower()
            if stripped:
                words.append(stripped)
        return words

    @staticmethod
    def _parse_replacements(raw_text: str) -> dict[str, str]:
        replacements = {}
        for index, line in enumerate(raw_text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped:
                continue
            if "=" not in stripped:
                raise ValueError(f"Line {index} must use typo=correction format.")
            wrong, corrected = stripped.split("=", 1)
            wrong = wrong.strip().lower()
            corrected = corrected.strip()
            if not wrong or not corrected:
                raise ValueError(
                    f"Line {index} must have both a typo and a correction."
                )
            replacements[wrong] = corrected
        return replacements
