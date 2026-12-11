"""Tema visual unico de la app: paleta, fuentes y estilos ttk.

Todo con stdlib (ttk clam). Cambiar la identidad visual es tocar este archivo.
"""

from tkinter import ttk

COLORS = {
    "app_bg": "#EEF2F5",
    "card": "#FFFFFF",
    "header": "#17212B",
    "header_sub": "#B9C4D0",
    "ink": "#16202B",
    "label": "#344054",
    "muted": "#667085",
    "border": "#D0D5DD",
    "accent": "#2563EB",
    "accent_dark": "#1D4ED8",
    "tab_bg": "#DCE3EA",
    "success_bg": "#ECFDF3",
    "success_fg": "#067647",
    "error_bg": "#FEF3F2",
    "error_fg": "#B42318",
}

FONT = "DejaVu Sans"
BASE_FONT = (FONT, 10)
FIELD_FONT = (FONT, 9, "bold")
ENTRY_FONT = (FONT, 10)
HEADING_FONT = (FONT, 17, "bold")
SUBTITLE_FONT = (FONT, 9)


def apply_theme(root):
    """Configura root y los estilos ttk usados por toda la ventana."""
    root.configure(bg=COLORS["app_bg"])

    style = ttk.Style(root)
    if "clam" in style.theme_names():
        style.theme_use("clam")

    style.configure("App.TFrame", background=COLORS["app_bg"])
    style.configure("Card.TFrame", background=COLORS["card"])

    style.configure("TLabel", background=COLORS["app_bg"], foreground=COLORS["ink"], font=BASE_FONT)
    style.configure("Card.TLabel", background=COLORS["card"], foreground=COLORS["ink"], font=BASE_FONT)
    style.configure("Heading.TLabel", background=COLORS["app_bg"], foreground=COLORS["ink"], font=HEADING_FONT)
    style.configure("Muted.TLabel", background=COLORS["app_bg"], foreground=COLORS["muted"], font=SUBTITLE_FONT)
    style.configure("FieldLabel.TLabel", background=COLORS["card"], foreground=COLORS["label"], font=FIELD_FONT)

    style.configure(
        "TEntry",
        fieldbackground=COLORS["card"],
        foreground=COLORS["ink"],
        bordercolor=COLORS["border"],
        lightcolor=COLORS["border"],
        darkcolor=COLORS["border"],
        padding=(10, 6),
        font=ENTRY_FONT,
    )
    style.map("TEntry", bordercolor=[("focus", COLORS["accent"]), ("active", COLORS["border"])])

    style.configure(
        "Accent.TButton",
        background=COLORS["accent"],
        foreground="#FFFFFF",
        borderwidth=0,
        padding=(14, 9),
        font=(FONT, 10, "bold"),
    )
    style.map(
        "Accent.TButton",
        background=[("active", COLORS["accent_dark"]), ("pressed", COLORS["accent_dark"])],
        foreground=[("active", "#FFFFFF")],
    )

    style.configure("TNotebook", background=COLORS["app_bg"], borderwidth=0)
    style.configure(
        "TNotebook.Tab",
        background=COLORS["tab_bg"],
        foreground=COLORS["label"],
        padding=(18, 9),
        font=(FONT, 9, "bold"),
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", COLORS["card"])],
        foreground=[("selected", COLORS["accent_dark"])],
    )

    style.configure("TSeparator", background=COLORS["border"])
