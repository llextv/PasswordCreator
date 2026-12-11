
import tkinter as tk
from tkinter import ttk
import secrets
import string
import os
import base64

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


root = tk.Tk()
root.title("Password Creator")
root.iconbitmap("icon.ico")
root.geometry("450x450")

frm = ttk.Frame(root, padding=15)
frm.pack(fill="both", expand=True)

contents = tk.StringVar(value="25")
password = tk.StringVar()
aes_key = tk.StringVar()
status = tk.StringVar()


def generate_password():
  try:
    length = int(contents.get())
    if length <= 0 or length > 1024:
      password.set("Length must be between 1 and 1024")
      return
    characters = string.ascii_letters + string.digits
    new_password = ''.join(
      secrets.choice(characters)
      for _ in range(length)
    )
    password.set(new_password)

    root.clipboard_clear()
    root.clipboard_append(new_password)
    root.update()
    status.set("Password copied to clipboard!")
  except ValueError:
    status.set("Please enter a valid number!")


def generate_aes_key():
  key = os.urandom(32)
  encoded_key = base64.b64encode(key).decode("utf-8")
  aes_key.set(encoded_key)
  status.set("AES-256 key generated!")


def copy_aes_key():
  key = aes_key.get()

  if key:
    root.clipboard_clear()
    root.clipboard_append(key)
    root.update()
    status.set("AES key copied!")


ttk.Label(
  frm,
  text="Password Creator",
  font=("Arial", 16, "bold")
).pack(pady=10)
ttk.Label(frm, text="Password length:").pack()

ttk.Entry(
  frm,
  textvariable=contents,
  width=15
).pack(pady=5)

ttk.Button(
  frm,
  text="Generate Password",
  command=generate_password
).pack(pady=5)

ttk.Entry(
  frm,
  textvariable=password,
  width=45
).pack(pady=5)

ttk.Separator(frm).pack(fill="x", pady=10)

ttk.Label(
  frm,
  text="AES-256 Key Generator",
  font=("Arial", 12, "bold")
).pack()

ttk.Button(
  frm,
  text="Generate AES-256 Key",
  command=generate_aes_key
).pack(pady=5)

ttk.Entry(
  frm,
  textvariable=aes_key,
  width=45
).pack(pady=5)

ttk.Button(
  frm,
  text="Copy AES Key",
  command=copy_aes_key
).pack(pady=5)

ttk.Label(
  frm,
  textvariable=status,
  foreground="green"
).pack(pady=5)

root.mainloop()
