# 🔐 Password Creator

## About the Project

Password Creator is a small older personal project I developed using Python and Tkinter.

The goal was to create a simple desktop application capable of generating secure random passwords and AES-256 keys.

It was also a small opportunity to experiment with Python, graphical interfaces, and cryptography.

## Features

- **Password Generator:** Generate random passwords with a customizable length (1–1024 characters).
- **Automatic Clipboard Copy:** Generated passwords are automatically copied to the clipboard.
- **AES-256 Key Generator:** Generate random 256-bit cryptographic keys.
- **Base64 Encoding:** Display AES keys in Base64 format.
- **Clipboard Support:** Copy generated AES keys with one click.
- **Simple GUI:** Lightweight desktop interface built with Tkinter.

## Technologies Used

- Python
- Tkinter / ttk
- Secrets
- String
- OS
- Base64
- Cryptography

## Project Structure

```text
PasswordCreator/
│
├── main.py
├── icon.ico
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/PasswordCreator.git
cd PasswordCreator
```

Install the required dependency:

```bash
python -m pip install cryptography
```

Run the application:

```bash
python main.py
```

## Build (Windows)

The application can be packaged into a standalone Windows executable using PyInstaller.

Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Build the application:

```bash
python -m PyInstaller --clean --onefile --windowed --name PasswordCreator --icon=icon.ico --collect-all cryptography main.py
```

The executable will be available in the `dist/` directory.

## Note

This is an older, small personal project. It was mainly created for learning and experimentation.

The AES-256 key generator currently generates random keys but does not implement file encryption or decryption.

The project is not intended to be a complete password manager or a production-ready security solution.

---

**Initial made in 2022 and completly updated in 2026**