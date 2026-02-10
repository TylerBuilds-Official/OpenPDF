import os

from PyQt6.QtCore import (QObject,
                          QThread,
                          pyqtSignal)


class UnlockWorker(QObject):
    progress = pyqtSignal(str)
    done = pyqtSignal(int, int, list)

    def __init__(self, tasks, unlock_fn):
        super().__init__()
        self.tasks = tasks
        self.unlock_fn = unlock_fn
        self._cancel = False

    def cancel(self):
        self._cancel = True

    def run(self):
        successful_unlocks = []
        ok = fail = 0
        for src, dest in self.tasks:
            if self._cancel:
                break
            try:
                self.unlock_fn(src, dest)
                ok += 1
                successful_unlocks.append(src)
                self.progress.emit(f"✓ {os.path.basename(src)} ⟶ {os.path.basename(dest)}")
            except Exception as e:
                fail += 1
                self.progress.emit(f"✗ {os.path.basename(src)}: {e}")
        self.done.emit(ok, fail, successful_unlocks)