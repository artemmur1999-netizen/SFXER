from PyInstaller.__main__ import run
import os
from tkinter import Tk, filedialog


def detect_type(path):
    try:
        with open(path, "rb") as f:
            header = f.read(4096)
    except:
        return "data"

    if header.startswith(b"MZ") or header.startswith(b"\x7fELF"):
        return "binary"

    if header.count(b"\x00") > 10:
        return "binary"

    return "data"


def start(files, cmd, icon, main):
    args = [
        "app.py",
        "--onefile",
        "--console" if cmd else "--windowed",
        "--distpath=compiled/dist",
        "--workpath=compiled/build"
    ]

    for f in files:
        f = os.path.abspath(f)

        if detect_type(f) == "binary":
            args += ["--add-binary", f"{f};assets"]
        else:
            args += ["--add-data", f"{f};assets"]

    # settings
    settings_path = os.path.abspath("settings.txt")

    with open(settings_path, "w") as file:
        file.write("assets/" + os.path.basename(main))

    args += ["--add-data", f"{settings_path};."]

    # icon
    if icon:
        args.append(f"--icon={icon}")
    else:
        args.append("--icon=icon.ico")

    run(args)

    os.startfile(os.path.abspath("compiled/dist"))


# ---------------- GUI ----------------

Tk().withdraw()

files = filedialog.askopenfilenames(title="Select files")

cmd = int(input("is cmd (1/0): "))

ific = int(input("have icon (1/0): "))

if ific:
    icon = filedialog.askopenfilename(filetypes=[("Icon", "*.ico")])
else:
    icon = None

mainf = filedialog.askopenfilename(
    title="Select main file",
    filetypes=[("Executable", "*.exe *.bat"), ("All", "*.*")]
)

start(files, cmd, icon, mainf)