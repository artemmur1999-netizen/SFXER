import os
import sys

def res(path):
    base = getattr(sys, "_MEIPASS", os.getcwd())
    return os.path.join(base, path)