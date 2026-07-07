# OpenPDF

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/PyQt6-41CD52?logo=qt&logoColor=white)](https://pypi.org/project/PyQt6/)
[![PyMuPDF](https://img.shields.io/badge/PyMuPDF-EF4444)](https://pymupdf.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Construction plans routinely arrive with edit and print restrictions switched on for no defensible reason, which means you can't measure, annotate, or stamp the drawings you are required to work with. OpenPDF is the small desktop tool I built to fix that: drop the files in, get unrestricted copies out.

One honest note on scope: it removes owner-password restrictions (the print/copy/annotate locks) from files you can already open. If a document needs a password just to open, OpenPDF refuses to touch it. That lock is real security, and this is not a cracking tool.

## What it does

- Drag and drop files, or add them through the file and folder pickers
- Unlocks in batch on a background worker, with per-file progress and cancel
- Writes `filename_unlocked.pdf` copies; originals are never modified
- Optional custom output directory
- Dark-themed PyQt6 UI, ships as a single Windows exe

## How it works

PyMuPDF re-saves each document with `PDF_ENCRYPT_NONE`, dropping the restriction flags while leaving the content untouched. Files that require a user password to open raise an error instead of being processed.

## Running it

```bash
pip install PyQt6 pymupdf
python main.py
```

Or build the standalone exe:

```bash
pyinstaller OpenPDF.spec
```
