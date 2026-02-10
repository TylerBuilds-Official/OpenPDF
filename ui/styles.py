# styles.py
from __future__ import annotations
from assets import assets_rc

def _build_qss(p: dict[str, str]) -> str:
    return f"""
/* ---------- Global ---------- */
* {{
    font-family: Segoe UI, system-ui, -apple-system, Roboto, "Helvetica Neue", Arial;
    font-size: 10.5pt;
    color: {p["text"]};
}}
QMainWindow, QWidget {{
    background: {p["bg"]};
}}
QStatusBar {{
    background: {p["surface"]};
    color: {p["text-muted"]};
    border-top: 1px solid {p["border"]};
}}

/* ---------- Grouping ---------- */
QGroupBox {{
    background: {p["surface"]};
    border: 1px solid {p["border"]};
    border-radius: 8px;
    margin-top: 22px; /* space for title */
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    left: 4px;
    padding: 0px 4px;
    color: {p["text"]};
    background: transparent;
    font-weight: 600;
}}

/* ---------- Buttons ---------- */
QPushButton {{
    background: {p["primary"]};
    color: {p["on-primary"]};
    border: 0.5px solid {p["border"]};
    padding: 6px 6px;
    border-radius: 8px;
}}
QPushButton:hover {{
    background: {p["primary-hover"]};
}}
QPushButton:pressed {{
    background: {p["primary-pressed"]};
}}
QPushButton:disabled {{
    background: {p["surface-2"]};
    color: {p["text-disabled"]};
}}

/* Subtle/secondary buttons (use objectName 'btnSecondary') */
QPushButton#btnSecondary {{
    background: {p["surface-2"]};
    color: {p["text"]};
    border: 1px solid {p["border"]};
}}
QPushButton#btnSecondary:hover {{
    background: {p["surface"]};
}}

/* ---------- Inputs ---------- */
QLineEdit, QTextEdit {{
    background: {p["surface"]};
    color: {p["text"]};
    border: 1px solid {p["border"]};
    border-radius: 4px;
    padding: 2px 4px;
    selection-background-color: {p["accent"]};
    selection-color: {p["on-accent"]};
}}
QLineEdit:disabled, QTextEdit:disabled {{
    background: {p["surface-2"]};
    color: {p["text-disabled"]};
    border-color: {p["border"]};
}}
QLineEdit:focus, QTextEdit:focus {{
    border: 1px solid {p["focus"]};
    outline: none;
}}

QLabel {{
    color: {p["text-muted"]};
    background: transparent;
}}

/* ---------- Lists ---------- */
QListWidget {{
    background: {p["surface"]};
    border: 1px solid {p["border"]};
    border-radius: 8px;
    padding: 6px;
}}
QListWidget::item {{
    padding: 6px 8px;
    border-radius: 6px;
}}
QListWidget::item:selected {{
    background: {p["accent"]};
    color: {p["on-accent"]};
}}
QListWidget::item:hover {{
    background: {p["surface-2"]};
    color: {p["text"]};
}}

/* Optional: specific log styling via objectName */
QTextEdit#text_log {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace;
    font-size: 12pt;
}}

/* ---------- Checkboxes ---------- */
QCheckBox {{
    spacing: 8px;
    color: {p["text"]};
    background: transparent;
}}
QCheckBox::indicator {{
    width: 14px; height: 14px;
    border-radius: 5px;
    border: 1px solid {p["border"]};
    background: {p["surface"]};
}}
QCheckBox::indicator:hover {{
    border-color: {p["focus"]};
}}
QCheckBox::indicator:checked {{
    background: {p["bg"]};
    border: 1px solid {p["accent"]};
    image: url(:/icons/check.png);
}}
QCheckBox::indicator:disabled {{
    background: {p["surface-2"]};
    border-color: {p["border"]};
}}

/* ---------- Splitter ---------- */
QSplitter::handle {{
    background: {p["surface-2"]};
}}
QSplitter::handle:hover {{
    background: {p["surface"]};
}}
QSplitter::handle:horizontal {{
    width: 6px;
}}
QSplitter::handle:vertical {{
    height: 6px;
}}

/* ---------- Scrollbars ---------- */
QScrollBar {{
background: transparent;
}}
QScrollBar:vertical, QScrollBar:horizontal {{
    background: {p["scrollbar-color"]};
    border: none;
    border-radius: 6px;
    margin: 0px;
}}
QScrollBar::handle:vertical, QScrollBar::handle:horizontal {{
    background: {p["scrollbar-color"]};
    border-radius: 6px;
    min-height: 24px;
    min-width: 24px;
}}
QScrollBar::handle:hover {{
    background: {p["scrollbar-hover"]};
}}
QScrollBar::add-line, QScrollBar::sub-line {{
    width: 0; height: 0; /* hide arrows */
}}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical,
QScrollBar::add-page:horizontal,
QScrollBar::sub-page:horizontal {{
    background: {p["scrollbar-background"]};     
    border-radius: 0px;
}}

/* ---------- ProgressBar (future use) ---------- */
QProgressBar {{
    background: {p["surface"]};
    color: {p["text"]};
    border: 1px solid {p["border"]};
    border-radius: 8px;
    text-align: center;
}}
QProgressBar::chunk {{
    background: {p["accent"]};
    border-radius: 8px;
}}



/* ---------- Subtle borders for containers ---------- */
#InputPDFSGrp{{
    font-size: 15pt;
    margin-top: 29px;

}}
"""

def dark() -> str:
    p = {
        "bg":           "#0f1115",
        "surface":      "#171a21",
        "surface-2":    "#1f2430",
        "text":         "#e6e8ee",
        "text-muted":   "#b4b8c2",
        "text-disabled":"#7a808f",
        "border":       "#2a2f3a",
        "primary":      "#3b82f6",
        "primary-hover":"#2f6fe0",
        "primary-pressed":"#285ec3",
        "on-primary":   "#ffffff",
        "accent":       "#405d82",
        "on-accent":    "#0a0c10",
        "focus":        "#6a788a",
        "scrollbar-color": "#2f3c4d",
        "scrollbar-background": "#192029",
        "scrollbar-hover": "#42546b"
    }
    return _build_qss(p)

def light() -> str:
    p = {
        "bg":           "#f6f7fb",
        "surface":      "#ffffff",
        "surface-2":    "#f0f2f6",
        "text":         "#1a1d24",
        "text-muted":   "#5a6170",
        "text-disabled":"#8d93a1",
        "border":       "#d7dbe4",
        "primary":      "#2563eb",
        "primary-hover":"#1e54cc",
        "primary-pressed":"#1947ad",
        "on-primary":   "#ffffff",
        "accent":       "#16a34a",
        "on-accent":    "#ffffff",
        "focus":        "#7c3aed",
        "scrollbar-color": "#667b96",
        "scrollbar-background": "#9da5b0",
        "scrollbar-hover": "#5678a3"
    }
    return _build_qss(p)

def apply(app, theme: str = "dark") -> None:
    app.setStyleSheet(dark() if theme.lower() == "dark" else light())
