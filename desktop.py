"""Small Tk building blocks. Vendored so each NBS tool runs on its own."""

import base64
import ctypes
import os
import sys
import tkinter as tk
from pathlib import Path
from tkinter import ttk

PAPER = "#F5F5EF"
CARD = "#FFFFFF"
INK = "#162F30"
MUTED = "#506867"
ACCENT = "#006D59"
MINT = "#D5F3DD"
LINE = "#DCE4DE"
WARN = "#A63421"
FONT = "Segoe UI"


def data_directory(app: str) -> Path:
    base = Path(os.environ.get("LOCALAPPDATA", Path.home() / ".local" / "share"))
    path = base / "NBS" / "data" / app
    path.mkdir(parents=True, exist_ok=True)
    return path


def row(parent, bg=None, **layout):
    frame = tk.Frame(parent, bg=bg or parent["bg"])
    frame.pack(fill="x", **layout)
    return frame


def label(parent, text="", size=10, *, color=INK, bold=False, **options):
    return tk.Label(
        parent,
        text=text,
        fg=color,
        bg=parent["bg"],
        font=(FONT, size, "bold" if bold else "normal"),
        bd=0,
        padx=0,
        pady=0,
        **options,
    )


def button(parent, title, action, *, primary=False):
    bg, fg = (ACCENT, CARD) if primary else (LINE, INK)
    widget = tk.Button(
        parent,
        text=title,
        command=action,
        bg=bg,
        fg=fg,
        activebackground=MINT,
        activeforeground=INK,
        cursor="hand2",
        relief="flat",
        bd=0,
        padx=14,
        pady=8,
        font=(FONT, 10, "bold"),
    )
    widget.bind(
        "<Enter>", lambda _: widget.configure(bg="#005347" if primary else "#C7DCD1")
    )
    widget.bind("<Leave>", lambda _: widget.configure(bg=bg))
    return widget


def entry(parent, variable, width=20):
    field = tk.Entry(
        parent,
        textvariable=variable,
        width=width,
        relief="flat",
        highlightthickness=1,
        highlightbackground=LINE,
        highlightcolor=ACCENT,
        font=(FONT, 11),
        fg=INK,
        bg=CARD,
        insertbackground=INK,
    )
    return field


def table(parent, columns, *, height=8):
    frame = tk.Frame(parent, bg=LINE, padx=1, pady=1)
    frame.pack(fill="both", expand=True)
    tree = ttk.Treeview(
        frame,
        columns=[key for key, _ in columns],
        show="headings",
        selectmode="extended",
        height=height,
    )
    for name, width in columns:
        tree.heading(name, text=name, anchor="w")
        tree.column(name, width=width, minwidth=40)
    scroll = ttk.Scrollbar(frame, command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)
    scroll.pack(side="right", fill="y")
    tree.pack(fill="both", expand=True)
    return tree


class Window(tk.Tk):
    """Use point-based fonts and size the window relative to display scaling."""

    def __init__(self, title, subtitle, width=800, height=550):
        if sys.platform == "win32":
            ctypes.windll.user32.SetProcessDPIAware()
        super().__init__()
        self.title("NBS " + title)
        self.configure(bg=PAPER)
        scale = self.winfo_fpixels("1i") / 96
        w = min(int(width * scale), self.winfo_screenwidth() - 48)
        h = min(int(height * scale), self.winfo_screenheight() - 92)
        self.geometry(f"{w}x{h}")
        self.minsize(
            min(w, int(width * scale * 0.88)), min(h, int(height * scale * 0.94))
        )
        self.iconphoto(True, tk.PhotoImage(data=base64.b64decode(ICON)))
        self.option_add("*Font", (FONT, 10))
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=CARD,
            fieldbackground=CARD,
            rowheight=int(scale * 34),
            foreground=INK,
            borderwidth=0,
            font=(FONT, 10),
        )
        style.map(
            "Treeview", background=[("selected", MINT)], foreground=[("selected", INK)]
        )
        style.configure(
            "Treeview.Heading",
            padding=(6, 8),
            relief="flat",
            background=LINE,
            foreground=INK,
            font=(FONT, 10, "bold"),
        )
        header = row(self, INK)
        label(header, "NBS", 13, bold=True, color="#A3F2B7").pack(
            side="left", padx=(24, 12), pady=19
        )
        label(header, title, 15, bold=True, color=CARD).pack(side="left")
        label(header, subtitle, color="#C4D8D2").pack(side="right", padx=24)
        self.body = tk.Frame(self, bg=PAPER)
        self.body.pack(fill="both", expand=True, padx=24, pady=20)

    def run(self):
        if "--smoke-test" in sys.argv:
            self.after(500, self.destroy)
        self.mainloop()


# Embedded for zipapp compatibility. No extraction or network access on startup.
ICON = "iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAEdklEQVR4nMVXXWgcVRT+7s9sZjazsU1MKq0/aasElW4sRbBVUCoVBaUmdB8KAUV8EBShIH3RNxVB3wSfREigoJASKPpW2qpFXxRSVm21P7aNbdBGqW02O5udmXvl3Jndnd1k1900bQ8MO7Nzz3zfOfc7957LQJbLCUxOhn1DW9cLR78Jjd0ANgGwADDcmGkAPoDfwXAo9NjH//w2PVvBZJWbgS2P7IZgnzDON0ApaE1+q2eMMYBzaKUuI9SvX/npxCHCNtGty2afh7S+NMBKhWCMr0LkjaahtWKcCyKCwH/hr3z+K9b/0KN3QZbznPP+GFysMnADDR0SCaXUHIJUVjLp72NS9usgqAOnlDG+NAlKqWhWmxgXfCmmouBjJ8YEBcoJE/4+CaZHoZSO014FD/wAZa9MD7GOGLGH3W0bkOU0Qv8VrxWjd4Y7M/cpOwUrJZMkeISpRyU0BjU0awTvW9+LTcMbEfphVQ2cM/zy3a8oLZQgpKgjQffSktjy3MPm17zTgEwJXPh5BlcuzkHWSLD4/aAEYzIZBaV90Vs04G989BoWgoUoYqXhCBtHp77BZ/snkO5JVwkQaRUq2OkuvPTeGDJ3dCNQofHJSBefvjuOmVOXkLEt6DCROcZkHXhjFgicUlqZ16Iq4onRHTifv4DDE8fQ05dBGIT1UzBfNJmi/4kAX8MQlIOoDJfTDJoYORBw3SU5vEIRe94awQPbNkdgDaLjvMFH8KbgLQk0IxWGyszly++PIZ1Jm0y1Avg/4x07cG5EeM/Q3dj7dg6LRaoU3DoCZFQBhX8LeHxkO54eexKFq4Vl678d4x2NZvWZqOnhfnjz3opI8E7AVaCi1ZGIMFT1QKVHZbkSPfC2RmlACIHivIfD40dhdVlRicV6uHdoQ00PMdl2TbY7kPYAx7Vx5MDXyPS62Ln3KVy/et3oYf5aATtGHsPcH3+jVPDM+xC19aGV8fa5RpmgveCLDw7i4qkZOK5jVkDKBO0bz766Cz139pjlu92p4B3hm/VeoFQoYfydAyiXyiYDRIymhKy6D7RpHB0aRexkHJw7cR6TH06ZaTFbdBxwp50UxwqM1vnMWhfHPv8Wxw9+D3eNW7cn3HQCZJRyOx3r4WRND7eOgNYQloBXKGEioYdVmwKttYmo8UoaPaczDs5OJ/QQLPVpRUo2Ayc1u9I1+zmVGZVV2faX9IlGD72kh+PYmB3ErtxOeKpkegICd4ULK2U1JcEGssN+sisiIL/sY919A3hw+5BpJqgvpLKmD04fyZvVj0glfYiI3d2Fbc9srfWsFEjKwukfz2L2zGy0giaJaB2wgeHhM4zxzZVerfJBAqbWLGpKa32p020v2y2btkwpsykZn3g8kUg51JTWgWsar7U6J6HZFATfj0RbbqYgJWHZdDKrt2ZKJx8i5q51W7fl0WBlNpdAT932gwmfO/nDnxz6FToumWOT1rSi6JsBXQEnLMKMsHM5QWc07YcvauAyk1KwG2nymhh9k75NGIRFmNXD6e08nv8HSBlyVoVDbFsAAAAASUVORK5CYII="
