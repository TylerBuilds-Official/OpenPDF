from assets import assets_rc

import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QListWidget, QPushButton, QFileDialog, QLineEdit, QLabel, QCheckBox,
    QTextEdit, QGroupBox, QSizePolicy, QStyle
)

from ui.controller_ui import ControllerUI
from ui.file_list_widget import FileListWidget

APP_TITLE = "OpenPDF"

class MainWindow(QMainWindow):


    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(APP_TITLE)
        self.resize(400, 700)
        self.build_ui_layout()
        self.setWindowIcon(QIcon(":/icons/OpenPDF_ico.ico"))


    # ---------- Top-level UI ----------
    def build_ui_layout(self) -> None:
        central_widget = QWidget(self)
        central_layout = QVBoxLayout(central_widget)

        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.addWidget(self.build_left_pane())
        splitter.addWidget(self.build_right_pane())

        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 0)

        central_layout.addWidget(splitter)
        self.setCentralWidget(central_widget)
        self.statusbar = self.statusBar()
        self.statusbar.showMessage("Ready")


    def build_left_pane(self):
        left_pane = QWidget()
        left_layout = QVBoxLayout(left_pane)

        input_group = QGroupBox("Input PDFs")
        input_group_layout = QVBoxLayout(input_group)

        buttons_row = QHBoxLayout()
        self.button_add_files = QPushButton("Add Files")
        self.button_add_folder = QPushButton("Add Folder")
        self.button_remove_selected = QPushButton("Remove Selected")
        buttons_row.addWidget(self.button_add_files)
        buttons_row.addWidget(self.button_add_folder)
        buttons_row.addWidget(self.button_remove_selected)

        self.list_input_files = FileListWidget()
        self.list_input_files.setSelectionMode(QListWidget.SelectionMode.ExtendedSelection)

        input_group_layout.addLayout(buttons_row)
        input_group_layout.addWidget(self.list_input_files)
        left_layout.addWidget(input_group)

        # -- Custom Names for Styles -- #
        input_group.setObjectName("InputPDFSGrp")


        return left_pane

    # ---------- Right side: options, actions, log ----------
    def build_right_pane(self) -> QWidget:
        right_pane = QWidget()
        right_layout = QVBoxLayout(right_pane)

        # Options group
        options_group = QGroupBox("Options")
        options_layout = QVBoxLayout(options_group)


        options_top_row = QHBoxLayout()


        self.use_custom_outpath_check = QCheckBox("Use custom output path")

        # Output directory controls
        output_row = QHBoxLayout()
        self.label_output_dir = QLabel("Output:")
        self.input_output_dir = QLineEdit()
        self.button_browse_output_dir = QPushButton("Browse")

        options_top_row.addWidget(self.use_custom_outpath_check, Qt.AlignmentFlag.AlignLeft)

        output_row.addWidget(self.label_output_dir)
        output_row.addWidget(self.input_output_dir)
        output_row.addWidget(self.button_browse_output_dir)

        options_layout.addLayout(options_top_row)
        options_layout.addLayout(output_row)

        right_layout.addWidget(options_group)

        # Actions group
        actions_group = QGroupBox("Actions")
        actions_layout = QHBoxLayout(actions_group)
        self.button_unlock_selected = QPushButton("Unlock Selected")
        self.button_unlock_all = QPushButton("Unlock All")
        self.button_clear_list = QPushButton("Clear List")
        actions_layout.addWidget(self.button_unlock_selected)
        actions_layout.addWidget(self.button_unlock_all)
        actions_layout.addStretch(1)
        actions_layout.addWidget(self.button_clear_list)
        right_layout.addWidget(actions_group)

        # Log group
        log_group = QGroupBox("Log")
        log_layout = QVBoxLayout(log_group)
        self.text_log = QTextEdit()
        self.text_log.setReadOnly(True)
        log_layout.addWidget(self.text_log)
        right_layout.addWidget(log_group, 1)

        # -- Custom Names for Styles -- #

        self.text_log.setObjectName("text_log")
        actions_group.setObjectName("ActionsGrp")
        options_group.setObjectName("OptionsGrp")
        self.button_clear_list.setObjectName("btnSecondary")
        self.button_add_folder.setObjectName("btnSecondary")
        self.button_remove_selected.setObjectName("btnSecondary")

        return right_pane



