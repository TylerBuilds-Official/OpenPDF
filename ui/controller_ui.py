import os
from glob import glob

from typing import List

from PyQt6.QtCore import QObject, QThread, Qt
from PyQt6.QtWidgets import (QFileDialog,
                             QListWidgetItem)

from utility.unlock import unlock
from utility.unlock_worker import UnlockWorker

class ControllerUI(QObject):
    def __init__(self, ui) -> None:
        super().__init__(parent=ui)
        self.ui = ui
        self.ui.list_input_files.drop_callback = self.add_files_from_drop
        self.wire_signals()
        self.on_custom_outpath_toggled(self.ui.use_custom_outpath_check.isChecked())


    def wire_signals(self):
        self.ui.use_custom_outpath_check.toggled.connect(self.on_custom_outpath_toggled)
        self.ui.button_add_files.clicked.connect(self.add_files)
        self.ui.button_add_folder.clicked.connect(self.add_folder)
        self.ui.button_remove_selected.clicked.connect(self.remove_selected)
        self.ui.button_browse_output_dir.clicked.connect(self.choose_output_dir)
        self.ui.button_unlock_selected.clicked.connect(self.unlock_selected)
        self.ui.button_unlock_all.clicked.connect(self.unlock_all)
        self.ui.button_clear_list.clicked.connect(self.clear_list)

    def _existing_fullpaths(self) -> set[str]:
        """Collect full paths from the list (works with old/full-text items too)."""
        paths = set()
        for i in range(self.ui.list_input_files.count()):
            item = self.ui.list_input_files.item(i)
            full = item.data(Qt.ItemDataRole.UserRole) or item.text()
            paths.add(os.path.normpath(full))
        return paths

    def add_files(self) -> None:
        paths, _ = QFileDialog.getOpenFileNames(self.ui, "Add PDFs", "", "PDF Files (*.pdf)")
        if not paths:
            return

        existing = self._existing_fullpaths()
        new = [os.path.normpath(p) for p in paths if os.path.normpath(p) not in existing]

        for p in new:
            item = QListWidgetItem(os.path.basename(p))  # show only file name
            item.setData(Qt.ItemDataRole.UserRole, p)  # store full path
            self.ui.list_input_files.addItem(item)

        self.log(f"Added {len(new)} file(s). ({len(paths) - len(new)} duplicates ignored)")

    def add_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(self.ui, "Select Folder")
        if not folder:
            return

        pdfs = glob(os.path.join(folder, "**", "*.pdf"), recursive=True)
        existing = self._existing_fullpaths()
        new = [os.path.normpath(p) for p in pdfs if os.path.normpath(p) not in existing]

        for p in new:
            item = QListWidgetItem(os.path.basename(p))
            item.setData(Qt.ItemDataRole.UserRole, p)
            self.ui.list_input_files.addItem(item)

        self.log(f"Scanned folder: {folder} • Added {len(new)} PDF(s) ({len(pdfs) - len(new)} duplicates ignored)")

    def add_files_from_drop(self, paths: list[str]) -> None:
        pdfs: list[str] = []
        for p in paths:
            if os.path.isdir(p):
                pdfs.extend(glob(os.path.join(p, "**", "*.pdf"), recursive=True))
            elif p.lower().endswith(".pdf"):
                pdfs.append(p)

        existing = self._existing_fullpaths()
        new = []
        for p in pdfs:
            n = os.path.normpath(p)
            if n not in existing:
                new.append(n)

        for p in new:
            item = QListWidgetItem(os.path.basename(p))
            item.setData(Qt.ItemDataRole.UserRole, p)
            self.ui.list_input_files.addItem(item)

        self.log(f"Added {len(new)} PDF(s) from drop. ({len(pdfs) - len(new)} duplicates ignored)")
        self.update_status()

    def choose_output_dir(self) -> None:
        folder = QFileDialog.getExistingDirectory(self.ui, "Choose Output Folder")
        if folder:
            self.ui.input_output_dir.setText(folder)
            self.log(f"Output set to: {folder}")


    def unlock_selected(self) -> None:
        files = [
            (i.data(Qt.ItemDataRole.UserRole) or i.text())
            for i in self.ui.list_input_files.selectedItems()
        ]
        if not files:
            self.log("No selection.")
            return
        self.unlock_files(files)


    def unlock_all(self) -> None:
        files = [
            (self.ui.list_input_files.item(i).data(Qt.ItemDataRole.UserRole)
             or self.ui.list_input_files.item(i).text())
            for i in range(self.ui.list_input_files.count())
        ]
        if not files:
            self.log("No files in list.")
            return
        self.unlock_files(files)


    def unlock_files(self, files: List[str]) -> None:
        if getattr(self, "_busy", False):
            self.log("Already working.")
            return

        use_custom = self.ui.use_custom_outpath_check.isChecked()
        out_dir = self.ui.input_output_dir.text().strip() if use_custom else None
        if use_custom and not out_dir:
            self.log("Set an output folder first (or uncheck custom output).")
            return

        cleaned = []
        for p in files:
            p = os.path.normpath(p)
            if not os.path.isfile(p) or not p.lower().endswith(".pdf"):
                self.log(f"Skipping (missing/not a PDF): {p}")
                continue
            cleaned.append(p)
        if not cleaned:
            self.log("No valid PDFs to unlock.")
            return

        tasks = [(src, self._build_dest_path(src, out_dir)) for src in cleaned]

        self._set_busy(True)
        self.update_status(working=True)

        self.thread = QThread(self.ui)
        self.worker = UnlockWorker(tasks, unlock)  # unlock must accept (src, dest)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.progress.connect(self.log)
        self.worker.done.connect(self._on_unlock_done)
        self.worker.done.connect(self.thread.quit)
        self.worker.done.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        if len(files) > 1:
            self.log(f"Unlocking {len(files)} files...")
        else:
            self.log(f"Unlocking {len(files)} file...")
        self.thread.start()

    def _on_unlock_done(self, ok: int, fail: int, success_files: list):
        self._set_busy(False)
        self.log(f"Finished. Success: {ok}, Failed: {fail}")

        if success_files:
            success_set = {os.path.normpath(p) for p in success_files}
            for i in reversed(range(self.ui.list_input_files.count())):
                item = self.ui.list_input_files.item(i)
                full_path = item.data(Qt.ItemDataRole.UserRole) or item.text()
                if os.path.normpath(full_path) in success_set:
                    it = self.ui.list_input_files.takeItem(i)
                    del it
            self.ui.list_input_files.clearSelection()

        self.update_status()

    def on_custom_outpath_toggled(self, checked: bool) -> None:
        if checked:
            self.ui.input_output_dir.setEnabled(True)
            self.ui.button_browse_output_dir.setEnabled(True)
        else:
            self.ui.input_output_dir.setEnabled(False)
            self.ui.button_browse_output_dir.setEnabled(False)
            self.log("Output path unset.")


            # -- List Functions -- #

    def remove_selected(self) -> None:
        idxs = sorted({i.row() for i in self.ui.list_input_files.selectedIndexes()}, reverse=True)
        if not idxs:
            self.log("No selection.")
            return
        for row in idxs:
            item = self.ui.list_input_files.takeItem(row)
            del item

        self.update_status()

        if len(idxs) == 1:
            self.log(f"Removed {len(idxs)} item.")
        else:
            self.log(f"Removed {len(idxs)} items.")


    def clear_list(self) -> None:
        self.ui.list_input_files.clear()
        self.log("Cleared list.")

        # -- Log Helper -- #

    def log(self, msg: str) -> None:
        self.ui.text_log.append(f'{msg}\n━━━━')

    def update_status(self, working=False) -> None:
        if not working:
            pdf_count = self.ui.list_input_files.count()
            if pdf_count:
                msg = f"Ready: {pdf_count} PDFs"
                self.ui.statusbar.showMessage(msg)
            else:
                msg = "Ready"
                self.ui.statusbar.showMessage(msg)
            self.log(msg)
        else:
            msg = "Working..."
            self.ui.statusbar.showMessage(msg)
            self.log(msg)

    def _build_dest_path(self, src: str, out_dir: str | None) -> str:
        base_dir = out_dir if out_dir else os.path.dirname(src)
        stem = os.path.splitext(os.path.basename(src))[0]
        dest = os.path.join(base_dir, f"{stem}_unlocked.pdf")

        i = 1
        while os.path.exists(dest):
            dest = os.path.join(base_dir, f"{stem}_unlocked({i}).pdf")
            i += 1
        return dest

    def _set_busy(self, busy: bool) -> None:
        self._busy = busy
        for w in [
            self.ui.button_add_files, self.ui.button_add_folder, self.ui.button_remove_selected,
            self.ui.button_browse_output_dir, self.ui.button_unlock_selected, self.ui.button_unlock_all,
            self.ui.button_clear_list, self.ui.use_custom_outpath_check, self.ui.input_output_dir
        ]:
            w.setEnabled(not busy)
